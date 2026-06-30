# FinScout — Agentic AI Financial Research Assistant

An autonomous AI agent that researches a company or financial topic by planning
and executing multi-step tool use (web search + calculation), then returns a
structured brief. Built with LangChain, LangGraph, and LangSmith.

## What it does
You type a company/topic; the agent decides which tools to use (web search via
Tavily, a calculator), gathers info across multiple steps, and outputs a brief
with a Summary, Key Numbers, and Risks.

## Tech
- Python
- LangGraph (the agent loop: think → use tool → repeat)
- LangChain (LLM + tool wiring)
- LangSmith (tracing / evaluation)
- OpenAI gpt-4o-mini, Tavily web search

## Setup
1. `pip install -r requirements.txt`
2. Create a `.env` file:
   ```
   OPENAI_API_KEY=sk-...
   TAVILY_API_KEY=tvly-...
   LANGSMITH_TRACING=true
   LANGSMITH_API_KEY=lsv2-...
   LANGSMITH_PROJECT=finscout
   ```
3. `python finscout.py`

## Files
- `hello_agent.py` — minimal LLM call (learning step 1)
- `agent.py` — first agent with one tool (learning step 2)
- `research_agent.py` — agent with web search (learning step 3)
- `finscout.py` — the finished interactive tool

## Resume bullet
**FinScout — Agentic AI Research Assistant** · Python, LangChain, LangGraph, LangSmith
Built an autonomous AI agent that researches financial topics via multi-step
planning and tool use (web search, computation), with LangSmith tracing for
evaluation and debugging.
