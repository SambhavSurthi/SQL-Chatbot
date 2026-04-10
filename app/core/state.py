import json
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

import streamlit as st


CHAT_STORE_PATH = Path("data") / "chat_sessions.json"
NEW_CHAT_TITLE = "New Chat"


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _ensure_store_dir() -> None:
    CHAT_STORE_PATH.parent.mkdir(parents=True, exist_ok=True)


def _load_chat_sessions() -> dict:
    if not CHAT_STORE_PATH.exists():
        return {}
    try:
        data = json.loads(CHAT_STORE_PATH.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def _save_chat_sessions() -> None:
    _ensure_store_dir()
    CHAT_STORE_PATH.write_text(
        json.dumps(st.session_state.chat_sessions, indent=2),
        encoding="utf-8",
    )


def _build_chat_title(messages: list[dict]) -> str:
    for message in messages:
        if message.get("role") == "user":
            title = str(message.get("content", NEW_CHAT_TITLE)).strip()
            if title:
                return title[:50]
    return NEW_CHAT_TITLE


def _create_chat_record() -> tuple[str, dict]:
    chat_id = uuid4().hex
    now = _now_iso()
    return chat_id, {
        "title": NEW_CHAT_TITLE,
        "messages": [],
        "created_at": now,
        "updated_at": now,
    }


def _sorted_chat_ids() -> list[str]:
    return sorted(
        st.session_state.chat_sessions.keys(),
        key=lambda chat_id: st.session_state.chat_sessions[chat_id].get("updated_at", ""),
        reverse=True,
    )


def _sync_active_chat() -> None:
    active_id = st.session_state.active_chat_id
    record = st.session_state.chat_sessions.get(active_id)
    if record is None:
        return
    record["messages"] = st.session_state.messages
    record["title"] = _build_chat_title(st.session_state.messages)
    record["updated_at"] = _now_iso()
    _save_chat_sessions()


def list_chat_choices() -> list[str]:
    return _sorted_chat_ids()


def get_chat_label(chat_id: str) -> str:
    record = st.session_state.chat_sessions.get(chat_id, {})
    title = record.get("title", NEW_CHAT_TITLE)
    updated = record.get("updated_at", "")
    stamp = updated[:16].replace("T", " ") if updated else ""
    return f"{title} ({stamp})" if stamp else title


def switch_active_chat(chat_id: str) -> None:
    if chat_id not in st.session_state.chat_sessions:
        return
    st.session_state.active_chat_id = chat_id
    st.session_state.messages = st.session_state.chat_sessions[chat_id].get("messages", [])


def create_new_chat() -> None:
    chat_id, record = _create_chat_record()
    st.session_state.chat_sessions[chat_id] = record
    st.session_state.active_chat_id = chat_id
    st.session_state.messages = []
    _save_chat_sessions()


def delete_active_chat() -> None:
    active_id = st.session_state.active_chat_id
    st.session_state.chat_sessions.pop(active_id, None)

    if not st.session_state.chat_sessions:
        chat_id, record = _create_chat_record()
        st.session_state.chat_sessions[chat_id] = record

    new_active = _sorted_chat_ids()[0]
    st.session_state.active_chat_id = new_active
    st.session_state.messages = st.session_state.chat_sessions[new_active].get("messages", [])
    _save_chat_sessions()


def init_session_state() -> None:
    if "chat_sessions" not in st.session_state:
        sessions = _load_chat_sessions()
        if not sessions:
            chat_id, record = _create_chat_record()
            sessions = {chat_id: record}
        st.session_state.chat_sessions = sessions

    if "active_chat_id" not in st.session_state or st.session_state.active_chat_id not in st.session_state.chat_sessions:
        st.session_state.active_chat_id = _sorted_chat_ids()[0]

    if "messages" not in st.session_state:
        st.session_state.messages = st.session_state.chat_sessions[st.session_state.active_chat_id].get("messages", [])
    if "db" not in st.session_state:
        st.session_state.db = None
    if "db_label" not in st.session_state:
        st.session_state.db_label = ""
    if "data_source" not in st.session_state:
        st.session_state.data_source = ""
    if "mongo_collection" not in st.session_state:
        st.session_state.mongo_collection = None


def reset_chat() -> None:
    st.session_state.messages = []
    _sync_active_chat()


def append_message(
    role: str,
    content: str,
    sql: str | None = None,
    table_data: list[dict] | None = None,
    query_text: str | None = None,
    query_language: str | None = None,
) -> None:
    message = {"role": role, "content": content}
    if sql:
        message["sql"] = sql
    if query_text:
        message["query_text"] = query_text
    if query_language:
        message["query_language"] = query_language
    if table_data:
        message["table_data"] = table_data
    st.session_state.messages.append(message)
    _sync_active_chat()
