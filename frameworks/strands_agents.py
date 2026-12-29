"""Skip The Rest in a Strands agent. pip install strands-agents mcp"""
from mcp.client.streamable_http import streamable_http_client
from strands import Agent
from strands.tools.mcp import MCPClient

skip_the_rest = MCPClient(lambda: streamable_http_client("https://skiptherest.com/mcp"))


def ask(question, model=None):
    with skip_the_rest:
        agent = Agent(model=model, tools=skip_the_rest.list_tools_sync())
        return agent(question)


if __name__ == "__main__":
    print(ask("What does Acuity Scheduling cost for 20 people, and where does that stand?"))
