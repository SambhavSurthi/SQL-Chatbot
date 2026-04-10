def is_safe_query(sql: str) -> bool:
    normalized = sql.strip().lower()
    if not (normalized.startswith("select") or normalized.startswith("with")):
        return False

    blocked_keywords = [
        " insert ",
        " update ",
        " delete ",
        " drop ",
        " alter ",
        " truncate ",
        " pragma ",
    ]
    wrapped = f" {normalized} "
    return not any(keyword in wrapped for keyword in blocked_keywords)


def validate_query(sql_query: str, dialect: str) -> None:
    if not is_safe_query(sql_query):
        raise ValueError("Only read-only SELECT queries are allowed.")

    if dialect == "sqlite" and "information_schema" in sql_query.lower():
        raise ValueError("Generated SQL is not SQLite-compatible. Please try rephrasing your question.")
