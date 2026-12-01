I am taking a graded AI/ML Engineer screening round for Evonence (a Google Cloud partner; the drive is part of a "Google Cloud AI Hackathon"). The attached Use_Case_Details.docx describes the AI agent I must build. The dataset they gave me is in the same folder as the docx. Build a complete, working, submission-ready agent that scores highly against that document. Work through the phases below in order and do not skip any.

## Phase 0 — Understand before coding
1. Read the use-case document fully. Extract EVERY bullet from "Objective", "Key Considerations", "Expected Output", "Submission Requirements" and the example interaction into a numbered REQUIREMENTS CHECKLIST (R1, R2, ...). Treat this checklist as the grading rubric. Show it to me before you write any code.
2. Inspect the dataset in full, not just the first rows. Count records/files, list every field and how often each one is present, and look for value distributions, time ranges, duplicates, odd file names and missing fields. Note every "trap": data that matters but sits in an unexpected place (e.g. severity written inside message text instead of a severity field, ANSI colour codes, nested payloads, redacted values, mixed file formats). Report what you found, including the real story or incidents in the data, so we both know what correct answers look like.

## Phase 1 — Tech stack (fixed)
- Python + Google ADK (google-adk) + Gemini. Read the model name from an env var (GEMINI_MODEL) with a current, generally available Gemini model as the default.
- Use tools (Python functions with clear docstrings and typed args) for anything that needs data access. The LLM must answer from tool results, not from memory.
- If the use case needs external verification (web search), wrap ADK's built-in google_search in its own sub-agent and expose it to the main agent through AgentTool. ADK does not allow built-in tools to be mixed with function tools in the same agent.
- If the use case involves images, the agent must accept images uploaded in the `adk web` chat, AND provide a tool that loads a dataset image by file name, so the complete dataset can be processed.
- Keep it simple. Add a vector DB or RAG only if the data is too big for tool-based search.

## Phase 2 — Exact folder structure (the grading rules depend on this)
```
code/                      <- top folder MUST be named "code" (rule). It is NOT a Python package. No __init__.py here.
  <usecase>_agent/         <- the ADK agent package (e.g. log_agent, image_agent). NEVER name a package "code" (it clashes with Python's stdlib module).
    __init__.py            <- from . import agent
    agent.py               <- root_agent defined here
    tools.py               <- data loading + tool functions
    prompts.py             <- system instruction
  data/                    <- the dataset given to me (the knowledge source), copied unchanged
  run_dataset.py           <- (if the use case says "demonstrate on the complete dataset") runs the agent over every item and saves reports to outputs/
  requirements.txt         <- pinned versions that I actually installed
  .env.example             <- placeholders only, e.g. GOOGLE_API_KEY=your_key_here, GOOGLE_GENAI_USE_VERTEXAI=FALSE, GEMINI_MODEL=...
  README.md                <- what it does, setup, how to run (`adk web` from inside code/), example questions, design decisions
  .gitignore
```
Load .env so that it works when `adk web` is run from inside `code/`. Never put my real API key in any file you create.

## Phase 3 — Agent quality requirements
- **Preprocess the data generically.** Normalize every record (strip ANSI codes, flatten nested payloads, derive missing fields such as severity from the text, group related records into runs/sessions/cases). NO hard-coding of specific values, file names, error messages or answers from this dataset. Detection must use generic patterns, because reviewers check that the agent generalizes.
- **Tools should cover:** a dataset overview, flexible search/filter, fetching one item with its surrounding context, a detail tool per group (e.g. get_run / analyze_image), and anything else the checklist needs. Each tool returns compact, structured JSON that includes the IDs and timestamps needed for citations.
- **The system instruction must enforce:**
  - Always call tools before answering questions about the data.
  - Label every claim as **Observed/Confirmed** (directly visible in the data), **Inferred** (reasoned, not proven), or **Verified** (checked against an external source, with the source cited). Use whichever labels the document uses.
  - Cite evidence (IDs, timestamps, exact snippets, visual clues).
  - Explicitly state limitations and uncertainty. Never fabricate. When there is not enough evidence, say "cannot be determined from the data".
  - Give confidence levels where the document asks for them.
  - Support follow-up questions by referring back to earlier turns ("that run", "this image").
  - Politely refuse topics outside the use case.
  - Use the exact output structure or field names the document specifies (e.g. the report table fields), in that order, and omit a field only when it truly cannot be determined.
- Keep code clean and readable, with short comments and no dead code, no debugging prints, no notebooks.

## Phase 4 — Test it for real
1. Install the requirements in a venv OUTSIDE the code/ folder (or delete it afterwards), and run the agent end to end using my key from my local .env.
2. Write a DEMO SCRIPT: an ordered list of 8–15 questions that together prove EVERY item of the requirements checklist. Map each question to the R-numbers it proves. It must include: the example questions from the document, at least two follow-up questions, one question the data cannot answer (to show honest limitations), one uncertain/ambiguous case, and, if required, coverage of the complete dataset.
3. Run every demo question yourself (via ADK's runner in a small test script, or `adk run`). Check each answer against the real data from Phase 0 and fix the prompt or tools until all of them are correct, evidence-backed and properly labelled. Show me the final answers.
4. Run run_dataset.py (if it applies) and confirm that every item produced a report.

## Phase 5 — Submission cleanup
- Delete from code/: __pycache__, venv/.venv, node_modules, .ipynb_checkpoints, .adk/ session files, *.db, outputs from test runs (unless the document asks for them), the real .env, and any test scratch files.
- Re-check that a fresh setup works by following only the README.
- Print the final tree of code/ and a table of: requirement R# → where in the code it is implemented → which demo question proves it.

## Phase 6 — Tell me exactly what to do next
- The demo questions to ask in `adk web`, in order, one screenshot per question, with the full question and answer visible.
- A reminder that the .docx must contain ONLY the screenshots, in that order.
- Upload rules: upload the `code` FOLDER (NOT a zip) via "Code Files"; the .docx via "Output File"; pick the correct Use Case ID; type the Use Case Name exactly as in the document. Only one submission is allowed per use case.

Ask me questions only if something is truly blocking. Otherwise, make sensible decisions and note them in the README.
