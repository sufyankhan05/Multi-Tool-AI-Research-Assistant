from langchain.agents.middleware import (
    wrap_tool_call,
    ModelCallLimitMiddleware,
    ToolCallLimitMiddleware
)

from langchain_core.messages import ToolMessage

from langchain_core.tools import ToolException


@wrap_tool_call
def handle_tool_execution(request, handler):

    name = request.tool_call["name"]

    print(f"\nExecuting tool: {name}")

    try:

        result = handler(request)

        print(f"Tool finished: {name}")

        return result

    except ToolException as error:

        return ToolMessage(
            content=str(error),
            tool_call_id=request.tool_call["id"],
            status="error"
        )


agent_middleware = [

    handle_tool_execution, # Monitor tools and report known tool errors

    ModelCallLimitMiddleware(
        run_limit=8
    ),

    ToolCallLimitMiddleware(
        run_limit=8
    ),

    ToolCallLimitMiddleware(
        tool_name="web_search",
        run_limit=3
    )
]