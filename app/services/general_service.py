from langchain_core.prompts import ChatPromptTemplate

GENERAL_PROMPT = ChatPromptTemplate.from_template(
    """
You are a helpful assistant.
Answer the user clearly and concisely.

User question:
{question}
"""
)


def answer_general_question(llm, question: str) -> str:
    prompt = GENERAL_PROMPT.format_messages(question=question)
    response = llm.invoke(prompt)
    if hasattr(response, "content"):
        return str(response.content)
    return str(response)
