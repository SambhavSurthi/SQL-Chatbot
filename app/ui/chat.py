import pandas as pd
import streamlit as st

from app.core.state import append_message
from app.llm.factory import build_llm
from app.services.context_service import build_chat_context
from app.services.general_service import answer_general_question
from app.services.intent_service import infer_intent
from app.services.nosql_query_service import run_nl_mongo_query
from app.services.query_service import run_nl_query


def render_chat_history() -> None:
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if message.get("table_data"):
                st.dataframe(pd.DataFrame(message["table_data"]), use_container_width=True)
            if message.get("sql"):
                st.code(message["sql"], language="sql")
            elif message.get("query_text"):
                st.code(message["query_text"], language=message.get("query_language", "json"))


def respond_with_error(error_message: str) -> None:
    append_message(role="assistant", content=error_message)
    with st.chat_message("assistant"):
        st.error(error_message)


def handle_user_question(
    user_question: str,
    provider: str,
    general_model_name: str,
    data_model_name: str,
    api_key: str,
) -> None:
    append_message(role="user", content=user_question)
    with st.chat_message("user"):
        st.markdown(user_question)

    history_messages = st.session_state.messages[:-1]
    chat_context = build_chat_context(history_messages)

    if not api_key:
        respond_with_error("Please provide your API key in the sidebar first.")
        return

    has_data_connection = st.session_state.db is not None or st.session_state.mongo_collection is not None

    try:
        intent = infer_intent(user_question, has_data_connection=has_data_connection)

        if intent == "general":
            general_llm = build_llm(provider=provider, model_name=general_model_name, api_key=api_key)
            answer = answer_general_question(general_llm, user_question, chat_context)
            append_message(role="assistant", content=answer)
            with st.chat_message("assistant"):
                st.markdown(answer)
            return

        if st.session_state.mongo_collection is not None:
            data_llm = build_llm(provider=provider, model_name=data_model_name, api_key=api_key)
            mongo_query_text, summary, table_data = run_nl_mongo_query(
                collection=st.session_state.mongo_collection,
                llm=data_llm,
                question=user_question,
                chat_context=chat_context,
            )
            append_message(
                role="assistant",
                content=summary,
                table_data=table_data,
                query_text=mongo_query_text,
                query_language="json",
            )
            with st.chat_message("assistant"):
                st.markdown(summary)
                if table_data:
                    st.dataframe(pd.DataFrame(table_data), use_container_width=True)
                st.code(mongo_query_text, language="json")
            return

        if st.session_state.db is None:
            respond_with_error("Please connect a data source from the sidebar first.")
            return

        data_llm = build_llm(provider=provider, model_name=data_model_name, api_key=api_key)
        sql_query, summary, table_data = run_nl_query(
            st.session_state.db,
            data_llm,
            user_question,
            chat_context,
        )
        append_message(role="assistant", content=summary, sql=sql_query, table_data=table_data)
        with st.chat_message("assistant"):
            st.markdown(summary)
            if table_data:
                st.dataframe(pd.DataFrame(table_data), use_container_width=True)
            st.code(sql_query, language="sql")
    except Exception as exc:
        respond_with_error(f"Failed to run query: {exc}")
