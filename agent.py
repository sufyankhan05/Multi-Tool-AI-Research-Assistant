from langchain.agents import create_agent
from langchain.agents.middleware import ModelFallbackMiddleware
from langchain.agents.structured_output import (
    ToolStrategy
)

from models import get_model

from tools import tools

from schemas import ResearchResponse

from prompts import SYSTEM_PROMPT

from middleware import agent_middleware


def create_research_agent():

    primary, backup = get_model()


    agent = create_agent(

        model=primary,

        tools=tools,

        system_prompt=SYSTEM_PROMPT,

        middleware=[ModelFallbackMiddleware(backup), *agent_middleware], # Provides execution controls and error handling.#  The * operator unpacks your existing middleware list.
        response_format=ToolStrategy(
            ResearchResponse
        )
    )

    return agent