import os
from langchain_ollama import ChatOllama
from langchain_groq import ChatGroq

from config import OLLAMA_MODEL,GROQ_MODEL


def get_model():

    primary = ChatGroq(
    model=GROQ_MODEL,
    temperature=0,
    max_retries=2,
    timeout=30
    
    )

    
    backup =  ChatOllama(
        model=OLLAMA_MODEL,
        temperature=0,

    )




    return primary, backup