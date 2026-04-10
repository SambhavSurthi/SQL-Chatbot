from langchain_core.prompts import ChatPromptTemplate

SQL_PROMPT = ChatPromptTemplate.from_template(
    """
You are an expert SQL assistant.

Rules:
1. Generate only ONE valid SQL query.
2. Use only SELECT statements. Do not generate INSERT, UPDATE, DELETE, DROP, ALTER, TRUNCATE, or PRAGMA.
3. Use only tables and columns that exist in the schema.
4. The SQL dialect is: {dialect}. Use syntax compatible with this dialect only.
5. Only use these known tables: {table_names}
6. Do not use information_schema, pg_catalog, or mysql system tables.
7. Return SQL only. No explanation.

Conversation context:
{chat_context}

Database schema:
{schema}

User question:
{question}
"""
)


def extract_sql(text: str) -> str:
    cleaned = text.strip()
    if "```" not in cleaned:
        return cleaned.rstrip(";") + ";"

    parts = cleaned.split("```")
    for part in parts:
        candidate = part.strip()
        if not candidate:
            continue
        if candidate.lower().startswith("sql"):
            candidate = candidate[3:].strip()
        if candidate:
            return candidate.rstrip(";") + ";"

    return cleaned.rstrip(";") + ";"


def to_single_statement(sql: str) -> str:
    statements = [part.strip() for part in sql.split(";") if part.strip()]
    if not statements:
        return ""
    return statements[0].rstrip(";") + ";"


def generate_sql_from_question(db, llm, question: str, chat_context: str) -> tuple[str, str]:
    dialect = getattr(db, "dialect", "sql")
    table_names = ", ".join(db.get_usable_table_names())
    schema = db.get_table_info()

    prompt = SQL_PROMPT.format_messages(
        schema=schema,
        question=question,
        dialect=dialect,
        table_names=table_names or "No tables found",
        chat_context=chat_context,
    )
    sql_raw = llm.invoke(prompt)

    sql_text = str(sql_raw.content) if hasattr(sql_raw, "content") else str(sql_raw)
    sql_query = to_single_statement(extract_sql(sql_text))
    if not sql_query:
        raise ValueError("Model did not return a SQL query.")

    return str(dialect).lower(), sql_query
