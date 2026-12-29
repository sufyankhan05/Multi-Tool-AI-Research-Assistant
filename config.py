import os

from dotenv import load_dotenv

load_dotenv()


OLLAMA_MODEL = os.getenv(
    "OLLAMA_MODEL",
    "qwen2.5:3b"
)


GROQ_MODEL = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-120"
)


TAVILY_API_KEY = os.getenv(
    "TAVILY_API_KEY"
)

PRACTICE_MODE = os.getenv(
    "PRACTICE_MODE",
    "true"
).lower() == "true"