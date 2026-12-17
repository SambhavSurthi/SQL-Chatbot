from langchain_community.llms import HuggingFaceHub
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI

from app.config.constants import (
    PROVIDER_GEMINI,
    PROVIDER_GROQ,
    PROVIDER_OPENAI,
)


def build_llm(provider: str, model_name: str, api_key: str):

    if provider == PROVIDER_GEMINI:
        return ChatGoogleGenerativeAI(
            model=model_name,
            google_api_key=api_key,
            temperature=0,
        )

    if provider == PROVIDER_GROQ:
        return ChatGroq(
            model=model_name,
            groq_api_key=api_key,
            temperature=0,
        )

    if provider == PROVIDER_OPENAI:
        return ChatOpenAI(
            model=model_name,
            api_key=api_key,
            temperature=0,
        )

    return HuggingFaceHub(
        repo_id=model_name,
        huggingfacehub_api_token=api_key,
        model_kwargs={"temperature": 0, "max_new_tokens": 512},
    )
