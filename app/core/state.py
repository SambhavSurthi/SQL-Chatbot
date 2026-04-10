import streamlit as st


def init_session_state() -> None:
    if "messages" not in st.session_state:
        st.session_state.messages = []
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
