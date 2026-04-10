from langchain_community.utilities import SQLDatabase

from app.sql.executor import run_and_format_query
from app.sql.generator import generate_sql_from_question
from app.sql.safety import validate_query


def run_nl_query(db: SQLDatabase, llm, question: str, chat_context: str) -> tuple[str, str, list[dict]]:
    dialect, sql_query = generate_sql_from_question(db=db, llm=llm, question=question, chat_context=chat_context)
    validate_query(sql_query=sql_query, dialect=dialect)
    summary, table_data = run_and_format_query(db=db, sql_query=sql_query)
    return sql_query, summary, table_data
