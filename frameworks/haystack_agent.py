"""Skip The Rest in a Haystack agent. Start: python haystack_agent.py

pip install haystack-ai mcp-haystack
The model here is OpenAI's, with its key in OPENAI_API_KEY. Any other chat generator that takes tools works too."""
import os

from haystack.components.agents import Agent
from haystack.components.generators.chat import OpenAIChatGenerator
from haystack.dataclasses import ChatMessage
from haystack_integrations.tools.mcp import MCPToolset, StreamableHttpServerInfo

MODEL = os.getenv("MODEL", "gpt-5-mini")

skip_the_rest = MCPToolset(
    server_info=StreamableHttpServerInfo(url="https://skiptherest.com/mcp"),
    tool_names=["find_software", "get_software_cost", "compare_software"],
    eager_connect=True,
)


def ask(question):
    agent = Agent(
        chat_generator=OpenAIChatGenerator(model=MODEL),
        tools=skip_the_rest,
        system_prompt="Answer with the prices the tools give. Name the maker's page and the day each price was seen there.",
    )
    return agent.run(messages=[ChatMessage.from_user(question)])["last_message"].text


if __name__ == "__main__":
    try:
        print(ask("What does Acuity Scheduling cost for 20 people?"))
    finally:
        skip_the_rest.close()
