"""Skip The Rest in an agent of Google's ADK.

pip install "google-adk[mcp]"
Your key goes in the environment variable GOOGLE_API_KEY.
Start: save this as software_finder/agent.py, then run this beside that folder:
adk run software_finder "What does Acuity Scheduling cost for 20 people?" """
import os

from google.adk.agents import LlmAgent
from google.adk.tools.mcp_tool import McpToolset, StreamableHTTPConnectionParams

MODEL = os.getenv("MODEL", "your-model")  # fill in yours, one of Google's

skip_the_rest = McpToolset(
    connection_params=StreamableHTTPConnectionParams(url="https://skiptherest.com/mcp")
)

root_agent = LlmAgent(
    model=MODEL,
    name="software_finder",
    instruction="Find software for the user's team. Give each price with its source and its day.",
    tools=[skip_the_rest],
)
