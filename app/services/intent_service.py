GENERAL_PREFIXES = (
    "what is",
    "who is",
    "explain",
    "define",
    "difference between",
    "how to",
    "write",
    "summarize",
    "translate",
)

DATA_CUES = (
    "my db",
    "my database",
    "database",
    "table",
    "tables",
    "column",
    "columns",
    "rows",
    "records",
    "query",
    "sql",
    "postgres",
    "mysql",
    "sqlite",
    "mongodb",
    "collection",
    "csv",
    "dataset",
    "from my",
    "in my",
)


def infer_intent(question: str, has_data_connection: bool) -> str:
    normalized = question.strip().lower()

    if not has_data_connection:
        return "general"

    if normalized.startswith(GENERAL_PREFIXES) and "my " not in normalized and "database" not in normalized:
        return "general"

    if any(cue in normalized for cue in DATA_CUES):
        return "data"

    return "general"
