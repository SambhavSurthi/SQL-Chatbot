def run_nl_mongo_query(collection, llm, question: str, chat_context: str) -> tuple[str, str, list[dict]]:
    from app.nosql.executor import run_mongo_query
    from app.nosql.generator import generate_mongo_query

    sample_doc = collection.find_one() or {}
    sample_fields = list(sample_doc.keys())

    query_spec, query_text = generate_mongo_query(
        llm=llm,
        question=question,
        collection_name=collection.name,
        sample_fields=sample_fields,
        chat_context=chat_context,
    )
    summary, docs = run_mongo_query(collection=collection, query_spec=query_spec)
    return query_text, summary, docs
