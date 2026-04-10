import streamlit as st


def init_session_state() -> None:
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "db" not in st.session_state:
        st.session_state.db = None
    if "db_label" not in st.session_state:
        st.session_state.db_label = ""


def reset_chat() -> None:
    st.session_state.messages = []


def append_message(role: str, content: str, sql: str | None = None, table_data: list[dict] | None = None) -> None:
    message = {"role": role, "content": content}
    if sql:
        message["sql"] = sql
    if table_data:
        message["table_data"] = table_data
    st.session_state.messages.append(message)
