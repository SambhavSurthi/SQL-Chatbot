def build_chat_context(messages: list[dict], max_turns: int = 8) -> str:
    if not messages:
        return "No previous conversation context."

    relevant = []
    for message in messages:
        role = str(message.get("role", "")).strip().lower()
        if role not in {"user", "assistant"}:
            continue
        content = str(message.get("content", "")).strip()
        if not content:
            continue
        content = content[:600]
        relevant.append(f"{role}: {content}")

    if not relevant:
        return "No previous conversation context."

    return "\n".join(relevant[-(max_turns * 2) :])
