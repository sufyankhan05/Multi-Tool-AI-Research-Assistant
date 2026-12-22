import os
from langchain_ollama import ChatOllama
from langchain_google_genai import ChatGoogleGenerativeAI

from config import OLLAMA_MODEL,GEMINI_MODEL


def get_model():

    primary =  ChatOllama(
        model=OLLAMA_MODEL,
        temperature=0,
        max_retries=2,
        timeout=30
    )

    backup = ChatGoogleGenerativeAI(
    model=GEMINI_MODEL,
    temperature=0,
    
    )



    return primary, backup