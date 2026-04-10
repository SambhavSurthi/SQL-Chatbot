from collections.abc import Iterable


def _normalize_docs(docs: Iterable[dict]) -> list[dict]:
    normalized = []
    for doc in docs:
        copy_doc = dict(doc)
        if "_id" in copy_doc:
            copy_doc["_id"] = str(copy_doc["_id"])
        normalized.append(copy_doc)
    return normalized


def run_mongo_query(collection, query_spec: dict) -> tuple[str, list[dict]]:
    operation = str(query_spec.get("operation", "find")).lower()
    limit = int(query_spec.get("limit", 20) or 20)
    limit = max(1, min(limit, 200))

    if operation == "aggregate":
        pipeline = query_spec.get("pipeline", [])
        if not isinstance(pipeline, list):
            raise ValueError("Mongo aggregate pipeline must be a list.")
        if not any("$limit" in stage for stage in pipeline if isinstance(stage, dict)):
            pipeline.append({"$limit": limit})
        docs = list(collection.aggregate(pipeline))
    else:
        query_filter = query_spec.get("filter", {})
        projection = query_spec.get("projection")
        sort_spec = query_spec.get("sort", {})

        cursor = collection.find(query_filter, projection)
        if isinstance(sort_spec, dict) and sort_spec:
            sort_list = [(field, direction) for field, direction in sort_spec.items()]
            cursor = cursor.sort(sort_list)
        docs = list(cursor.limit(limit))

    normalized = _normalize_docs(docs)
    if not normalized:
        return "No matching documents found.", []

    columns = sorted({key for doc in normalized for key in doc.keys()})
    summary = f"Returned {len(normalized)} document(s). Fields: {', '.join(columns)}."
    return summary, normalized
