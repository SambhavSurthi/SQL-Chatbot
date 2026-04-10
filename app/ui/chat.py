import pandas as pd
import streamlit as st

from app.core.state import append_message
from app.llm.factory import build_llm
from app.services.query_service import run_nl_query


def render_chat_history() -> None:
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if message.get("table_data"):
                st.dataframe(pd.DataFrame(message["table_data"]), use_container_width=True)
            if message.get("sql"):
                st.code(message["sql"], language="sql")


def respond_with_error(error_message: str) -> None:
    append_message(role="assistant", content=error_message)
    with st.chat_message("assistant"):
        st.error(error_message)


def handle_user_question(user_question: str, provider: str, model_name: str, api_key: str) -> None:
    append_message(role="user", content=user_question)
    with st.chat_message("user"):
        st.markdown(user_question)

    if st.session_state.db is None:
        respond_with_error("Please connect a database from the sidebar first.")
        return

    if not api_key:
        respond_with_error("Please provide your API key in the sidebar first.")
        return

    try:
        llm = build_llm(provider=provider, model_name=model_name, api_key=api_key)
        sql_query, summary, table_data = run_nl_query(st.session_state.db, llm, user_question)
        append_message(
            role="assistant",
            content=summary,
            sql=sql_query,
            table_data=table_data,
        )
        with st.chat_message("assistant"):
            st.markdown(summary)
            if table_data:
                st.dataframe(pd.DataFrame(table_data), use_container_width=True)
            st.code(sql_query, language="sql")
    except Exception as exc:
        respond_with_error(f"Failed to run query: {exc}")
