import json

from langchain_core.prompts import ChatPromptTemplate

MONGO_PROMPT = ChatPromptTemplate.from_template(
    """
You are a MongoDB query assistant.
Generate a single JSON object only with this shape:
{
  "operation": "find" | "aggregate",
  "filter": {},
  "projection": {},
  "sort": {},
  "limit": 20,
  "pipeline": []
}

Rules:
1. For find, fill filter/projection/sort/limit.
2. For aggregate, fill pipeline and limit.
3. Never include explanations.
4. Use this collection name: {collection_name}
5. Use these sample fields: {sample_fields}

Conversation context:
{chat_context}

User question:
{question}
"""
)


def _extract_json(text: str) -> str:
    cleaned = text.strip()
    if "```" in cleaned:
        parts = cleaned.split("```")
        for part in parts:
            candidate = part.strip()
            if candidate.lower().startswith("json"):
                candidate = candidate[4:].strip()
            if candidate.startswith("{") and candidate.endswith("}"):
                return candidate
    return cleaned


def generate_mongo_query(
    llm,
    question: str,
    collection_name: str,
    sample_fields: list[str],
    chat_context: str,
) -> tuple[dict, str]:
    prompt = MONGO_PROMPT.format_messages(
        question=question,
        collection_name=collection_name,
        sample_fields=", ".join(sample_fields) if sample_fields else "unknown",
        chat_context=chat_context,
    )
    response = llm.invoke(prompt)
    content = str(response.content) if hasattr(response, "content") else str(response)

    parsed = json.loads(_extract_json(content))
    return parsed, json.dumps(parsed, indent=2)
