from langchain.agents import create_agent

from langchain.agents.structured_output import (
    ToolStrategy
)

from models import get_model

from tools import tools

from schemas import ResearchResponse

from prompts import SYSTEM_PROMPT

from middleware import agent_middleware


def create_research_agent():

    llm = get_model()

    agent = create_agent(

        model=llm,

        tools=tools,

        system_prompt=SYSTEM_PROMPT,

        middleware=agent_middleware, # Provides execution controls and error handling.

        response_format=ToolStrategy(
            ResearchResponse
        )
    )

    return agent