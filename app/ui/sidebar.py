import streamlit as st

from app.config.constants import (
    DB_MODE_CSV,
    DB_MODE_MONGODB,
    DB_MODE_MYSQL,
    DB_MODE_POSTGRES,
    DB_MODE_SQLITE,
    DB_MODE_URI,
    DEFAULT_MODELS,
    PROVIDER_MODEL_OPTIONS,
    PROVIDER_GEMINI,
    PROVIDER_GROQ,
    PROVIDER_HF,
    PROVIDER_OPENAI,
    SOURCE_DATA_MODELS,
)
from app.core.state import (
    create_new_chat,
    delete_active_chat,
    get_chat_label,
    list_chat_choices,
    reset_chat,
    switch_active_chat,
)
from app.db.connection import (
    connect_mongodb,
    connect_mysql,
    connect_postgresql,
    connect_with_uploaded_csv,
    connect_with_uploaded_sqlite,
    connect_with_uri,
)


def set_sql_connection(db, label: str, source: str) -> None:
    st.session_state.db = db
    st.session_state.db_label = label
    st.session_state.data_source = source
    st.session_state.mongo_collection = None


def set_mongo_connection(collection, label: str, source: str) -> None:
    st.session_state.db = None
    st.session_state.db_label = label
    st.session_state.data_source = source
    st.session_state.mongo_collection = collection


def render_uri_connection() -> None:
    db_uri = st.text_input(
        "Database URI",
        value="sqlite:///your_database.db",
        help="Examples: sqlite:///local.db, postgresql+psycopg2://user:pass@localhost:5432/dbname",
    )
    if st.button("Connect Database", use_container_width=True):
        try:
            db = connect_with_uri(db_uri)
            set_sql_connection(db=db, label=db_uri, source=DB_MODE_URI)
            st.success("Database connected")
        except Exception as exc:
            st.error(f"Connection failed: {exc}")


def render_postgres_connection() -> None:
    host = st.text_input("PostgreSQL Host", value="localhost")
    port = st.text_input("PostgreSQL Port", value="5432")
    database = st.text_input("PostgreSQL Database")
    username = st.text_input("PostgreSQL Username")
    password = st.text_input("PostgreSQL Password", type="password")

    if st.button("Connect PostgreSQL", use_container_width=True):
        try:
            db = connect_postgresql(
                host=host,
                port=port,
                database=database,
                username=username,
                password=password,
            )
            set_sql_connection(
                db=db,
                label=f"postgresql://{host}:{port}/{database}",
                source=DB_MODE_POSTGRES,
            )
            st.success("PostgreSQL connected")
        except Exception as exc:
            st.error(f"Connection failed: {exc}")


def render_mysql_connection() -> None:
    host = st.text_input("MySQL Host", value="localhost")
    port = st.text_input("MySQL Port", value="3306")
    database = st.text_input("MySQL Database")
    username = st.text_input("MySQL Username")
    password = st.text_input("MySQL Password", type="password")

    if st.button("Connect MySQL", use_container_width=True):
        try:
            db = connect_mysql(
                host=host,
                port=port,
                database=database,
                username=username,
                password=password,
            )
            set_sql_connection(
                db=db,
                label=f"mysql://{host}:{port}/{database}",
                source=DB_MODE_MYSQL,
            )
            st.success("MySQL connected")
        except Exception as exc:
            st.error(f"Connection failed: {exc}")


def render_csv_connection() -> None:
    uploaded_file = st.file_uploader("Upload CSV", type=["csv"])
    table_name = st.text_input("CSV table name", value="uploaded_data")

    if st.button("Connect CSV", use_container_width=True):
        if uploaded_file is None:
            st.warning("Please upload a CSV file first.")
            return

        try:
            db = connect_with_uploaded_csv(
                uploaded_file=uploaded_file,
                table_name=table_name,
            )
            set_sql_connection(
                db=db,
                label=f"CSV: {uploaded_file.name}",
                source=DB_MODE_CSV,
            )
            st.success("CSV connected as SQL table")
        except Exception as exc:
            st.error(
                f"Connection failed: {exc}. Ensure CSV has a header row "
                "and consistent delimiter (comma/semicolon)."
            )


def render_mongo_connection() -> None:
    mongo_uri = st.text_input(
        "MongoDB URI",
        value="mongodb://localhost:27017",
    )
    mongo_db = st.text_input("MongoDB Database")
    mongo_collection = st.text_input("MongoDB Collection")

    if st.button("Connect MongoDB", use_container_width=True):
        try:
            collection = connect_mongodb(
                uri=mongo_uri,
                database=mongo_db,
                collection=mongo_collection,
            )
            set_mongo_connection(
                collection=collection,
                label=f"mongodb://{mongo_db}/{mongo_collection}",
                source=DB_MODE_MONGODB,
            )
            st.success("MongoDB connected")
        except Exception as exc:
            st.error(f"Connection failed: {exc}")


def render_sqlite_file_connection() -> None:
    uploaded_file = st.file_uploader(
        "Upload .db or .sqlite",
        type=["db", "sqlite", "sqlite3"],
    )

    if st.button("Connect Uploaded File", use_container_width=True):
        if uploaded_file is None:
            st.warning("Please upload a SQLite file first.")
            return

        try:
            db = connect_with_uploaded_sqlite(uploaded_file)
            set_sql_connection(
                db=db,
                label=uploaded_file.name,
                source=DB_MODE_SQLITE,
            )
            st.success("SQLite file connected")
        except Exception as exc:
            st.error(f"Connection failed: {exc}")


def render_database_connection(db_mode: str) -> None:
    handlers = {
        DB_MODE_URI: render_uri_connection,
        DB_MODE_POSTGRES: render_postgres_connection,
        DB_MODE_MYSQL: render_mysql_connection,
        DB_MODE_CSV: render_csv_connection,
        DB_MODE_MONGODB: render_mongo_connection,
        DB_MODE_SQLITE: render_sqlite_file_connection,
    }

    handlers[db_mode]()


def render_chat_sessions() -> None:
    st.header("Conversations")

    chat_ids = list_chat_choices()
    active_chat_id = st.session_state.active_chat_id

    active_index = (
        chat_ids.index(active_chat_id)
        if active_chat_id in chat_ids
        else 0
    )

    selected_chat_id = st.selectbox(
        "Resume Previous Chat",
        options=chat_ids,
        index=active_index,
        format_func=get_chat_label,
    )

    if selected_chat_id != active_chat_id:
        switch_active_chat(selected_chat_id)

    col_left, col_right = st.columns(2)

    with col_left:
        if st.button("New Chat", use_container_width=True):
            create_new_chat()

    with col_right:
        if st.button("Delete Chat", use_container_width=True):
            delete_active_chat()


def render_sidebar() -> tuple[str, str, str, str]:
    with st.sidebar:

        # Chat Sessions
        render_chat_sessions()

        # Model Settings
        st.header("Model Settings")

        provider = st.selectbox(
            "Provider",
            [
                PROVIDER_GEMINI,
                PROVIDER_GROQ,
                PROVIDER_HF,
                PROVIDER_OPENAI,
            ],
        )

        provider_models = PROVIDER_MODEL_OPTIONS[provider]

        general_default = DEFAULT_MODELS[provider]

        general_index = (
            provider_models.index(general_default)
            if general_default in provider_models
            else 0
        )

        general_model_name = st.selectbox(
            "General Chat Model",
            options=provider_models,
            index=general_index,
        )

        # Data Source
        st.header("Data Source")

        db_mode = st.radio(
            "Connect via",
            [
                DB_MODE_URI,
                DB_MODE_SQLITE,
                DB_MODE_POSTGRES,
                DB_MODE_MYSQL,
                DB_MODE_CSV,
                DB_MODE_MONGODB,
            ],
            horizontal=False,
        )

        data_model_default = SOURCE_DATA_MODELS[provider][db_mode]

        data_index = (
            provider_models.index(data_model_default)
            if data_model_default in provider_models
            else 0
        )

        data_model_name = st.selectbox(
            "Data Model (for connected source)",
            options=provider_models,
            index=data_index,
        )

        api_key = st.text_input(
            "API key",
            type="password",
        )

        # Database Connection
        st.header("Connection")

        render_database_connection(db_mode)

        if (
            st.session_state.db is not None
            or st.session_state.mongo_collection is not None
        ):
            st.info(f"Connected: {st.session_state.db_label}")

        if st.button("Clear Chat", use_container_width=True):
            reset_chat()

    return (
        provider,
        general_model_name,
        data_model_name,
        api_key,
    )
