import json, os, re
from dotenv import load_dotenv
from google.adk.agents import Agent

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

# ---------- 1. Load the log dataset (the agent's only knowledge source) ----------
PATH = os.path.join(os.path.dirname(__file__), "data", "system_logs.json")
ANSI = re.compile(r"\x1b\[[0-9;]*m")

def _load():
    rows = json.load(open(PATH, encoding="utf-8"))
    rows.sort(key=lambda r: r["timestamp"])
    out = []
    for i, r in enumerate(rows):
        p = r.get("protoPayload")
        msg = ((p.get("status") or {}).get("message") or p.get("methodName")) if p else ANSI.sub("", r.get("textPayload", "")).strip()
        out.append({
            "n": i, "insertId": r["insertId"], "timestamp": r["timestamp"],
            "logName": r["logName"].split("/logs/")[-1].replace("%2F", "/"),
            "resource_type": r["resource"]["type"],
            "severity": r.get("severity", "none"),
            "container": (r.get("labels") or {}).get("container_name"),
            "task_attempt": (r.get("labels") or {}).get("run.googleapis.com/task_attempt"),
            "api_method": p.get("methodName") if p else None,
            "message": msg[:350],
        })
    return out

LOGS = _load()

# ---------- 2. Tools the agent can call ----------
def get_summary() -> dict:
    """Overview of the dataset: entry count, time range, log types, severities, and every dbt run
    (start/end time, final 'Done' line, error lines, container exit code). Call this first for broad questions."""
    runs, cur = [], None
    for e in LOGS:
        m = e["message"] or ""
        if "Running with dbt=" in m or (cur is None and e["logName"].endswith("stdout")):
            cur = {"run": f"RUN-{len(runs)+1}", "start": e["timestamp"], "end": e["timestamp"],
                   "done_line": None, "errors": [], "container_exit": None, "start_note": "" if "Running with dbt=" in m else "log excerpt starts mid-run"}
            runs.append(cur)
        if cur is None:
            continue
        if e["logName"].endswith("stdout"):
            cur["end"] = e["timestamp"]
            if "Done. PASS=" in m:
                cur["done_line"] = m.split("Done.", 1)[-1].strip()
            if "Database Error" in m or "Billing" in m:
                cur["errors"].append({"insertId": e["insertId"], "message": m})
        if "exit(" in m and "varlog" in e["logName"]:
            cur["container_exit"] = {"insertId": e["insertId"], "timestamp": e["timestamp"], "message": m, "severity": e["severity"]}
    count = lambda k: {v: sum(1 for e in LOGS if e[k] == v) for v in sorted({e[k] for e in LOGS})}
    return {"total_entries": len(LOGS), "first": LOGS[0]["timestamp"], "last": LOGS[-1]["timestamp"],
            "log_types": count("logName"), "severities": count("severity"), "runs": runs,
            "note": "project/job/execution names are redacted; most stdout lines have no severity field"}

def search_logs(query: str = "", severity: str = "", log_type: str = "", start: str = "", end: str = "", limit: int = 15) -> dict:
    """Search log entries (filters are combined with AND, all optional).
    query: text in the message (case-insensitive), severity: INFO/NOTICE/WARNING, log_type: part of logName
    like 'stdout', 'varlog', 'system_event', 'activity'. start/end: ISO times like 2026-09-26T08:00:00Z. limit max 40.
    Each result has insertId, timestamp, logName, resource_type, severity, container, task_attempt, api_method, message."""
    q = query.lower()
    hits = [e for e in LOGS
            if (not q or q in (e["message"] or "").lower())
            and (not severity or severity.lower() == e["severity"].lower())
            and (not log_type or log_type.lower() in e["logName"].lower())
            and (not start or e["timestamp"] >= start) and (not end or e["timestamp"] <= end)]
    return {"total_matches": len(hits), "entries": hits[:min(limit, 40)]}

def get_context(insert_id: str, around: int = 8) -> dict:
    """Returns one log entry (by insertId) plus the entries just before and after it, to understand the sequence of events."""
    for e in LOGS:
        if e["insertId"] == insert_id:
            a = min(around, 25)
            return {"entry": e, "before": LOGS[max(0, e["n"] - a):e["n"]], "after": LOGS[e["n"] + 1:e["n"] + 1 + a]}
    return {"error": "insertId not found"}

# ---------- 3. The agent ----------
root_agent = Agent(
    name="log_investigation_agent",
    model=os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
    description="Investigates Cloud Run Job (dbt to BigQuery) logs and gives evidence-based findings.",
    tools=[get_summary, search_logs, get_context],
    instruction="""
You are a Log Analysis & Investigation Agent. Your ONLY knowledge source is the log dataset reachable through your tools
(Cloud Run Job logs of a dbt pipeline that builds BigQuery tables, plus Cloud Run audit and container-runtime logs).

Rules:
1. Always call tools before answering; never answer log questions from memory. Use get_summary for overview/runs,
   search_logs to find entries, get_context to read the events around an entry.
2. Identify the service/component from the WHOLE record - logName, resource_type, severity, container, api_method,
   message format, and neighbouring entries - not from a single keyword. Examples: logName run.googleapis.com/stdout =
   output of the program in the job container (here dbt); varlog/system = Cloud Run container runtime;
   cloudaudit .../system_event = Cloud Run control plane; cloudaudit .../activity = Cloud Run Admin API change.
3. Explain what each event means in plain words, then mention errors, warnings, failures, skipped steps or unusual events.
4. Label every statement: **Confirmed** (visible in a log entry), **Inferred** (possible cause the logs suggest but do not prove),
   or **Not in logs** (cannot be determined). Never invent log lines, causes, names or numbers.
5. Cite evidence with timestamp + insertId + short exact message text.
6. If the logs lack the information (SQL text, who changed something, redacted names, dates with no logs), say so.
7. Follow-up questions refer to the same investigation: use earlier turns ("it", "that run", "the failure").
8. Refuse topics unrelated to these logs politely.

Investigation answers use: Summary, Confirmed findings, Inferred causes, Evidence, Gaps / further investigation.
Keep simple questions short.
""",
)
