"""Skip The Rest in an agent of Google's ADK. pip install "google-adk[mcp]", then: adk web"""
from google.adk.agents import LlmAgent
from google.adk.tools.mcp_tool import McpToolset, StreamableHTTPConnectionParams

skip_the_rest = McpToolset(
    connection_params=StreamableHTTPConnectionParams(url="https://skiptherest.com/mcp")
)

root_agent = LlmAgent(
    model="gemini-flash-latest",
    name="software_finder",
    instruction="Find software for the user's team. Give each price with its source and its day.",
    tools=[skip_the_rest],
)
