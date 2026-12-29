"""Skip The Rest in an agent of the OpenAI Agents SDK. pip install openai-agents"""
import asyncio

from agents import Agent, Runner
from agents.mcp import MCPServerStreamableHttp


async def ask(question):
    async with MCPServerStreamableHttp(params={"url": "https://skiptherest.com/mcp"}) as skip_the_rest:
        agent = Agent(name="Software finder", mcp_servers=[skip_the_rest])
        return (await Runner.run(agent, question)).final_output


if __name__ == "__main__":
    print(asyncio.run(ask("What does Acuity Scheduling cost for 20 people?")))
