import json
import uuid
from datetime import datetime, timezone
from pathlib import Path

import streamlit as st

from nvidia_api import generate_response

SESSIONS_FILE = Path(__file__).with_name("chat_sessions.json")


def load_sessions() -> list[dict]:
    if not SESSIONS_FILE.exists():
        return []
    try:
        sessions = json.loads(SESSIONS_FILE.read_text(encoding="utf-8"))
        return sessions if isinstance(sessions, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_sessions(sessions: list[dict]) -> None:
    SESSIONS_FILE.write_text(json.dumps(sessions, ensure_ascii=False, indent=2), encoding="utf-8")


def timestamp() -> str:
    return datetime.now(timezone.utc).isoformat()


def make_session(title: str = "New chat") -> dict:
    now = timestamp()
    return {
        "id": str(uuid.uuid4()),
        "title": title,
        "created_at": now,
        "updated_at": now,
        "messages": [],
    }


def sync_current_session() -> None:
    for session in st.session_state.sessions:
        if session["id"] == st.session_state.current_session_id:
            session["messages"] = [dict(message) for message in st.session_state.messages]
            if st.session_state.messages:
                first_user = next(
                    (message["content"] for message in st.session_state.messages if message["role"] == "user"),
                    None,
                )
                if first_user:
                    session["title"] = first_user.strip()[:40] + ("…" if len(first_user.strip()) > 40 else "")
            session["updated_at"] = timestamp()
            break
    save_sessions(st.session_state.sessions)


st.set_page_config(page_title="E-commerce Support", page_icon="🤖", layout="wide")

if "sessions" not in st.session_state:
    st.session_state.sessions = load_sessions()
    if not st.session_state.sessions:
        st.session_state.sessions = [make_session()]
        save_sessions(st.session_state.sessions)

if "current_session_id" not in st.session_state:
    latest_session = max(
        st.session_state.sessions,
        key=lambda session: session.get("updated_at", ""),
    )
    st.session_state.current_session_id = latest_session["id"]

if "messages" not in st.session_state:
    current_session = next(
        session for session in st.session_state.sessions
        if session["id"] == st.session_state.current_session_id
    )
    st.session_state.messages = [dict(message) for message in current_session.get("messages", [])]

st.title("E-commerce Customer Support")
st.caption("Ask about orders, shipping, returns, payments, and products.")

with st.sidebar:
    st.header("Sessions")
    if st.button("➕ New chat", use_container_width=True, type="primary"):
        sync_current_session()
        new_session = make_session()
        st.session_state.sessions.insert(0, new_session)
        st.session_state.current_session_id = new_session["id"]
        st.session_state.messages = []
        save_sessions(st.session_state.sessions)
        st.rerun()

    current_index = next(
        index for index, session in enumerate(st.session_state.sessions)
        if session["id"] == st.session_state.current_session_id
    )
    selected_id = st.radio(
        "Saved chats",
        options=[session["id"] for session in st.session_state.sessions],
        format_func=lambda session_id: next(
            session["title"] for session in st.session_state.sessions
            if session["id"] == session_id
        ),
        index=current_index,
        label_visibility="collapsed",
    )
    if selected_id != st.session_state.current_session_id:
        sync_current_session()
        st.session_state.current_session_id = selected_id
        selected_session = next(
            session for session in st.session_state.sessions
            if session["id"] == selected_id
        )
        st.session_state.messages = [dict(message) for message in selected_session.get("messages", [])]
        st.rerun()

    st.divider()
    st.header("Settings")
    temperature = st.slider("Temperature", 0.0, 2.0, 0.3, 0.1)
    if st.button("Clear chat", use_container_width=True):
        st.session_state.messages = []
        sync_current_session()
        st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask about an order, delivery, return, payment, or product..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    sync_current_session()
    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                answer = generate_response(
                    prompt,
                    temperature=temperature,
                    history=st.session_state.messages[:-1],
                )
            st.markdown(answer)
        st.session_state.messages.append({"role": "assistant", "content": answer})
        sync_current_session()
    except Exception as exc:
        st.error(f"Unable to generate a response: {exc}")
