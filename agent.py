"""
FinScout — Phase 2: Your first agent (with a tool)
Goal: the LLM now decides when to USE a tool, not just chat.
We start with a no-extra-signup tool (a calculator) so you see tool-calling work.
Run:  python agent.py
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent

load_dotenv()


# --- A tool: the agent can call this when it needs math ---
@tool
def calculator(expression: str) -> str:
    """Evaluate a simple math expression, e.g. '1200 * 0.07'."""
    try:
        return str(eval(expression))
    except Exception as e:
        return f"Error: {e}"


def main():
    if not os.getenv("OPENAI_API_KEY"):
        print("No API key found. Put it in your .env file.")
        return

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

    # create_react_agent = a ready-made LangGraph agent loop (think -> use tool -> repeat)
    agent = create_react_agent(llm, tools=[calculator])

    question = "If a stock rose 7% from $1200, what is the new price? Use the calculator."
    result = agent.invoke({"messages": [("user", question)]})

    # Print the agent's final answer (last message)
    print("\nAgent says:\n" + result["messages"][-1].content)


if __name__ == "__main__":
    main()
