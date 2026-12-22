from agent import create_research_agent

from config import PRACTICE_MODE

from langchain_core.tracers.langchain import (
    wait_for_all_tracers
)


agent = create_research_agent()


def ask_question(question):

    result = agent.invoke(

        {
            "messages": [
                {
                    "role": "user",
                    "content": question
                }
            ]
        },

        config={
            "run_name": "AI Research Assistant",
            "tags": ["phase2", "final-project"],
            "recursion_limit": 50,
            "metadata": {
                "version": "1.0",
                "practice_mode": PRACTICE_MODE
            }
        }
    )

    return result


def display_result(result):

    structured = result.get(
        "structured_response"
    )

    if structured is None:

        print("Structured response unavailable.")

        for message in result.get("messages", []):
            message.pretty_print()

        return

    print("\nANSWER")
    print(structured.answer)

    print("\nKEY FINDINGS")

    for finding in structured.key_findings:
        print("-", finding)

    if structured.calculation:

        print("\nCALCULATION")
        print(structured.calculation)

    print("\nSOURCES")

    for source in structured.sources:
        print("-", source)

    print(structured.model_dump_json(indent=4))

def main():

    print("AI Research Assistant")
    print("Type exit to stop.")

    if PRACTICE_MODE:
        print("Practice mode: fictional stadium data.")

    while True:

        question = input("\nYou: ").strip()

        if question.lower() == "exit":
            break

        if len(question) < 3:
            print("Enter a valid question.")
            continue

        try:

            result = ask_question(question)

            display_result(result)

        except Exception as error:

            print(
                "Agent execution failed:",
                type(error).__name__
            )


if __name__ == "__main__":

    try:

        main()

    finally:

        wait_for_all_tracers()