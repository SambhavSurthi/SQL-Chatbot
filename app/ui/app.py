from dotenv import load_dotenv
import streamlit as st

from app.core.state import init_session_state
from app.ui.chat import handle_user_question, render_chat_history
from app.ui.sidebar import render_sidebar


def run_app() -> None:
    load_dotenv()
    st.set_page_config(page_title="SQL Chatbot", page_icon="database", layout="wide")

    init_session_state()

    st.title("Data Chatbot")
    st.caption("Ask data questions across SQL/CSV/MongoDB, or ask general questions for regular assistant replies.")

    provider, general_model_name, data_model_name, api_key = render_sidebar()
    render_chat_history()

    user_question = st.chat_input("Ask a question about your data...")
    if user_question:
        handle_user_question(user_question, provider, general_model_name, data_model_name, api_key)
