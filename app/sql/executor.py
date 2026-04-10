from langchain_community.utilities import SQLDatabase
from sqlalchemy import text


def run_and_format_query(db: SQLDatabase, sql_query: str) -> tuple[str, list[dict]]:
    with db._engine.connect() as connection:
        result = connection.execute(text(sql_query))

        if not result.returns_rows:
            return "Query executed successfully. No rows returned.", []

        rows = [dict(row) for row in result.mappings().all()]

    if not rows:
        return "No matching rows found.", []

    row_count = len(rows)
    column_names = list(rows[0].keys())

    if row_count == 1 and len(column_names) == 1:
        only_col = column_names[0]
        return f"Result: {rows[0][only_col]}", rows

    columns_text = ", ".join(column_names)
    summary = f"Returned {row_count} row(s). Columns: {columns_text}."
    return summary, rows
