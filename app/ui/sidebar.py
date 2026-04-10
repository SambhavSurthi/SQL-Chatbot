import streamlit as st

from app.config.constants import DB_MODE_SQLITE, DB_MODE_URI, DEFAULT_MODELS, PROVIDER_GEMINI, PROVIDER_GROQ, PROVIDER_HF
from app.core.state import reset_chat
from app.db.connection import connect_with_uploaded_sqlite, connect_with_uri


def render_database_connection(db_mode: str) -> None:
    if db_mode == DB_MODE_URI:
        db_uri = st.text_input(
            "Database URI",
            value="sqlite:///your_database.db",
            help="Examples: sqlite:///local.db, postgresql+psycopg2://user:pass@localhost:5432/dbname",
        )
        if st.button("Connect Database", use_container_width=True):
            try:
                st.session_state.db = connect_with_uri(db_uri)
                st.session_state.db_label = db_uri
                st.success("Database connected")
            except Exception as exc:
                st.error(f"Connection failed: {exc}")
        return

    uploaded_file = st.file_uploader("Upload .db or .sqlite", type=["db", "sqlite", "sqlite3"])
    if st.button("Connect Uploaded File", use_container_width=True):
        if uploaded_file is None:
            st.warning("Please upload a SQLite file first.")
            return
        try:
            st.session_state.db = connect_with_uploaded_sqlite(uploaded_file)
            st.session_state.db_label = uploaded_file.name
            st.success("SQLite file connected")
        except Exception as exc:
            st.error(f"Connection failed: {exc}")


def render_sidebar() -> tuple[str, str, str]:
    with st.sidebar:
        st.header("Model Settings")
        provider = st.selectbox("Provider", [PROVIDER_GEMINI, PROVIDER_GROQ, PROVIDER_HF])

        model_name = st.text_input("Model name", value=DEFAULT_MODELS[provider])
        api_key = st.text_input("API key", type="password")

        st.header("Database Connection")
        db_mode = st.radio("Connect via", [DB_MODE_URI, DB_MODE_SQLITE], horizontal=False)
        render_database_connection(db_mode)

        if st.session_state.db is not None:
            st.info(f"Connected: {st.session_state.db_label}")

        if st.button("Clear Chat", use_container_width=True):
            reset_chat()

    return provider, model_name, api_key
