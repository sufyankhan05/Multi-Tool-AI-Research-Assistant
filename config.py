import os

from dotenv import load_dotenv

load_dotenv()


OLLAMA_MODEL = os.getenv(
    "OLLAMA_MODEL",
    "qwen2.5:3b"
)


# GEMINI_MODEL = os.getenv(
#     "GEMINI_MODEL",
#     "gemini3.5-flash"
# )
TAVILY_API_KEY = os.getenv(
    "TAVILY_API_KEY"
)

PRACTICE_MODE = os.getenv(
    "PRACTICE_MODE",
    "true"
).lower() == "true"