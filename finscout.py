"""
FinScout — Phase 4: The finished CLI tool
You type a company/topic; the agent researches it and returns a clean brief.
Run:  python finscout.py
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_tavily import TavilySearch
from langgraph.prebuilt import create_react_agent

load_dotenv()


@tool
def calculator(expression: str) -> str:
    """Evaluate a simple math expression, e.g. '1200 * 1.07'."""
    try:
        return str(eval(expression))
    except Exception as e:
        return f"Error: {e}"


SYSTEM = (
    "You are FinScout, a financial research assistant. "
    "Use web search to gather recent info and the calculator for any math. "
    "Always answer in this format:\n"
    "SUMMARY: 3 short bullets\n"
    "KEY NUMBERS: any relevant figures\n"
    "RISKS: 1-2 risks to watch"
)


def main():
    if not os.getenv("OPENAI_API_KEY") or not os.getenv("TAVILY_API_KEY"):
        print("Need OPENAI_API_KEY and TAVILY_API_KEY in your .env file.")
        return

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    agent = create_react_agent(
        llm, tools=[TavilySearch(max_results=3), calculator], prompt=SYSTEM
    )

    print("FinScout — type a company or topic to research (or 'quit').")
    while True:
        topic = input("\n> ").strip()
        if topic.lower() in ("quit", "exit", ""):
            break
        try:
            result = agent.invoke({"messages": [("user", f"Research: {topic}")]})
            print("\n" + result["messages"][-1].content)
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
