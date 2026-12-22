# This is where our agent gains external capabilities.

import requests

from langchain_core.tools import tool, ToolException

from config import TAVILY_API_KEY, PRACTICE_MODE

from schemas import SearchInput, CalculatorInput


@tool(args_schema=SearchInput)
def web_search(query: str) -> list[dict]:
    """Search the internet for factual information
    and return relevant sources and excerpts.
    """

    if PRACTICE_MODE:

        return [
            {
                "title": "Practice Stadium A",
                "url": "https://example.com/stadium-a",
                "content": "Stadium A has 50000 seats."
            },
            {
                "title": "Practice Stadium B",
                "url": "https://example.com/stadium-b",
                "content": "Stadium B has 35000 seats."
            }
        ]

    if not TAVILY_API_KEY:
        raise ToolException(
            "Search API key is missing."
        )

    try:

        response = requests.post(
            "https://api.tavily.com/search",

            headers={
                "Authorization": f"Bearer {TAVILY_API_KEY}"
            },

            json={
                "query": query,
                "max_results": 3,
                "search_depth": "basic"
            },

            timeout=15
        )

        response.raise_for_status()

        data = response.json()

        results = data.get("results", [])

        return [
            {
                "title": item["title"],
                "url": item["url"],
                "content": item["content"][:1000]
            }
            for item in results
        ]

    except (requests.RequestException, KeyError, ValueError) as error:

        raise ToolException(
            "Search failed or returned invalid data."
        ) from error


@tool(args_schema=CalculatorInput)
def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""

    return a * b


@tool(args_schema=CalculatorInput)
def subtract(a: float, b: float) -> float:
    """Subtract the second number from the first."""

    return a - b


@tool(args_schema=CalculatorInput)
def add(a: float, b: float) -> float:
    """Add two numbers."""

    return a + b


@tool(args_schema=CalculatorInput)
def divide(a: float, b: float) -> float:
    """Divide the first number by the second."""

    if b == 0:
        raise ToolException(
            "Division by zero is undefined."
        )

    return a / b


tools = [
    web_search,
    multiply,
    subtract,
    add,
    divide
]