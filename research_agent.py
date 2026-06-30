"""
FinScout — Phase 3: A research agent with web search
Goal: the agent now picks between TWO tools (web search + calculator)
and takes multiple steps to research a topic on its own.
Run:  python research_agent.py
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


def main():
    if not os.getenv("OPENAI_API_KEY") or not os.getenv("TAVILY_API_KEY"):
        print("Need OPENAI_API_KEY and TAVILY_API_KEY in your .env file.")
        return

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    search = TavilySearch(max_results=3)  # the web-search tool

    agent = create_react_agent(llm, tools=[search, calculator])

    question = (
        "Research the latest news on Nvidia. Give me a 3-bullet summary "
        "and flag one possible risk."
    )
    result = agent.invoke({"messages": [("user", question)]})
    print("\nAgent says:\n" + result["messages"][-1].content)


if __name__ == "__main__":
    main()
