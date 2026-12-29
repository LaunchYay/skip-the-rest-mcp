"""Skip The Rest in a Pydantic AI agent. Start: python pydantic_ai_agent.py

pip install pydantic-ai
Your key goes in the environment variable that your model's maker names."""
import os

from pydantic_ai import Agent
from pydantic_ai.mcp import MCPToolset

MODEL = os.getenv("MODEL", "provider:model")  # fill in yours

skip_the_rest = MCPToolset("https://skiptherest.com/mcp")


def ask(question):
    return Agent(MODEL, toolsets=[skip_the_rest]).run_sync(question).output


if __name__ == "__main__":
    print(ask("Put Acuity Scheduling and Booksy beside each other for 5 people."))
