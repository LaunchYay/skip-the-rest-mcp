"""Skip The Rest in Microsoft Agent Framework. Start: python example.py

pip install agent-framework-skip-the-rest agent-framework-openai
Your key goes in the environment variable OPENAI_API_KEY."""
import asyncio
import os

from agent_framework import Agent
from agent_framework.openai import OpenAIChatClient
from agent_framework_skip_the_rest import PriceSources, software_tools

MODEL = os.getenv("MODEL", "your-model")  # fill in yours


async def ask(question):
    prices = PriceSources(max_age_days=30)
    client = OpenAIChatClient(model=MODEL)  # or any other chat client of the framework
    agent = Agent(client=client, tools=software_tools(), middleware=[prices])
    answer = await agent.run(question)
    return answer.text, prices.sources


if __name__ == "__main__":
    text, sources = asyncio.run(ask("What does Acuity Scheduling cost for 20 people?"))
    print(text)
    for s in sources:
        print(s.tool, s.words, s.page, s.seen)
