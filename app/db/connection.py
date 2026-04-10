import tempfile
import re
from io import BytesIO
from pathlib import Path
from typing import Any
from urllib.parse import quote_plus
from uuid import uuid4

import pandas as pd
from langchain_community.utilities import SQLDatabase
from sqlalchemy import create_engine


def connect_with_uri(uri: str) -> SQLDatabase:
    return SQLDatabase.from_uri(uri)


def connect_with_uploaded_sqlite(uploaded_file: Any) -> SQLDatabase:
    temp_dir = Path(tempfile.gettempdir())
    db_path = temp_dir / uploaded_file.name
    db_path.write_bytes(uploaded_file.getvalue())
    return SQLDatabase.from_uri(f"sqlite:///{db_path}")


def connect_postgresql(
    host: str,
    port: str,
    database: str,
    username: str,
    password: str,
) -> SQLDatabase:
    encoded_password = quote_plus(password)
    uri = f"postgresql+psycopg2://{username}:{encoded_password}@{host}:{port}/{database}"
    return SQLDatabase.from_uri(uri)


def connect_mysql(
    host: str,
    port: str,
    database: str,
    username: str,
    password: str,
) -> SQLDatabase:
    encoded_password = quote_plus(password)
    uri = f"mysql+pymysql://{username}:{encoded_password}@{host}:{port}/{database}"
    return SQLDatabase.from_uri(uri)


def connect_with_uploaded_csv(uploaded_file: Any, table_name: str) -> SQLDatabase:
    raw_bytes = uploaded_file.getvalue()
    if not raw_bytes:
        raise ValueError("Uploaded CSV file is empty.")

    try:
        df = pd.read_csv(BytesIO(raw_bytes), sep=None, engine="python")
    except UnicodeDecodeError:
        # Fallback for common Windows-encoded CSV files.
        df = pd.read_csv(BytesIO(raw_bytes), sep=None, engine="python", encoding="latin-1")
    except Exception as exc:
        raise ValueError(f"Unable to parse CSV file: {exc}") from exc

    if df.empty and len(df.columns) == 0:
        raise ValueError("CSV does not contain readable columns.")

    safe_table_name = re.sub(r"\W", "_", table_name.strip() or "uploaded_data")
    if not safe_table_name:
        safe_table_name = "uploaded_data"
    if safe_table_name[0].isdigit():
        safe_table_name = f"t_{safe_table_name}"

    temp_dir = Path(tempfile.gettempdir())
    db_path = temp_dir / f"csv_upload_{uuid4().hex}.sqlite"
    engine = create_engine(f"sqlite:///{db_path}")
    df.to_sql(safe_table_name, engine, if_exists="replace", index=False)
    engine.dispose()

    return SQLDatabase.from_uri(f"sqlite:///{db_path}")


def connect_mongodb(uri: str, database: str, collection: str):
    try:
        from pymongo import MongoClient
    except ImportError as exc:
        raise ImportError("pymongo is required for MongoDB support. Install it first.") from exc

    client = MongoClient(uri)
    db = client[database]
    return db[collection]
