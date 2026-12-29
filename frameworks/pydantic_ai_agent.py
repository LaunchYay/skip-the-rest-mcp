"""Skip The Rest in a Pydantic AI agent. pip install pydantic-ai"""
from pydantic_ai import Agent
from pydantic_ai.mcp import MCPToolset

skip_the_rest = MCPToolset("https://skiptherest.com/mcp")


def ask(question, model):
    return Agent(model, toolsets=[skip_the_rest]).run_sync(question).output


if __name__ == "__main__":
    print(ask("Put Acuity Scheduling and Booksy beside each other for 5 people.", "openai:gpt-5"))
