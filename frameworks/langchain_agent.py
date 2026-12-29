"""Skip The Rest in a LangChain agent. pip install langchain langchain-mcp-adapters"""
import asyncio

from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient

skip_the_rest = MultiServerMCPClient(
    {"skip-the-rest": {"transport": "http", "url": "https://skiptherest.com/mcp"}}
)


async def ask(question, model):
    agent = create_agent(model, tools=await skip_the_rest.get_tools())
    answer = await agent.ainvoke({"messages": [{"role": "user", "content": question}]})
    return answer["messages"][-1].content


if __name__ == "__main__":
    print(asyncio.run(ask("Which booking tool fits a salon with 6 people?", "openai:gpt-5")))
