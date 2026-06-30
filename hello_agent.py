"""
FinScout — Phase 1: Hello Agent
Goal: confirm your setup works by making one LLM call.
Run:  python hello_agent.py
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Loads your API key from a file named .env (see .env.example)
load_dotenv()

def main():
    if not os.getenv("OPENAI_API_KEY"):
        print("No API key found. Create a .env file with OPENAI_API_KEY=your_key")
        return

    # The LLM. temperature=0 = more focused/consistent answers.
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

    # One simple call to prove everything is wired up.
    response = llm.invoke("In one sentence, what is an AI agent?")
    print("\nLLM says:\n" + response.content)

if __name__ == "__main__":
    main()
