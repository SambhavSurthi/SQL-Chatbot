import tempfile
from pathlib import Path
from typing import Any

from langchain_community.utilities import SQLDatabase


def connect_with_uri(uri: str) -> SQLDatabase:
    return SQLDatabase.from_uri(uri)


def connect_with_uploaded_sqlite(uploaded_file: Any) -> SQLDatabase:
    temp_dir = Path(tempfile.gettempdir())
    db_path = temp_dir / uploaded_file.name
    db_path.write_bytes(uploaded_file.getvalue())
    return SQLDatabase.from_uri(f"sqlite:///{db_path}")
