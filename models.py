from langchain_ollama import ChatOllama
from langchain_google_genai import ChatGoogleGenerativeAI

from config import OLLAMA_MODEL


def get_model():

    return ChatOllama(
        model=OLLAMA_MODEL,
        temperature=0
    )

        # return ChatGoogleGenerativeAI(
        # model=GEMINI_MODEL,
        # temperature=0
    # )