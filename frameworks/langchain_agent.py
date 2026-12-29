"""Skip The Rest in a LangChain agent. Start: python langchain_agent.py

pip install langchain langchain-mcp-adapters, and the LangChain package of your model's maker.
Your key goes in the environment variable that this package reads."""
import asyncio
import os

from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient

MODEL = os.getenv("MODEL", "provider:model")  # fill in yours

skip_the_rest = MultiServerMCPClient(
    {"skip-the-rest": {"transport": "http", "url": "https://skiptherest.com/mcp"}}
)


async def ask(question):
    agent = create_agent(MODEL, tools=await skip_the_rest.get_tools())
    answer = await agent.ainvoke({"messages": [{"role": "user", "content": question}]})
    return answer["messages"][-1].content


if __name__ == "__main__":
    print(asyncio.run(ask("Which booking tool fits a salon with 6 people?")))
