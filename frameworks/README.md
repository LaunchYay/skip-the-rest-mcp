# In your own agent

Skip The Rest is a remote MCP server without an account or a key, so every framework that takes a remote server can use it by its address: `https://skiptherest.com/mcp`. Your agent gets five tools, and all of them only read.

| Framework | File | Install |
| --- | --- | --- |
| [Strands Agents](https://strandsagents.com) | [strands_agents.py](strands_agents.py) | `pip install strands-agents mcp` |
| [LangChain](https://docs.langchain.com) | [langchain_agent.py](langchain_agent.py) | `pip install langchain langchain-mcp-adapters` |
| [Google ADK](https://adk.dev) | [google_adk/agent.py](google_adk/agent.py) | `pip install "google-adk[mcp]"` |
| [Pydantic AI](https://ai.pydantic.dev) | [pydantic_ai_agent.py](pydantic_ai_agent.py) | `pip install pydantic-ai` |
| [Haystack](https://haystack.deepset.ai) | [haystack_agent.py](haystack_agent.py) | `pip install haystack-ai mcp-haystack` |
| [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/) | [openai_agents.py](openai_agents.py) | `pip install openai-agents` |
| [Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/) | [example.py](microsoft_agent_framework/example.py) with [a small package](microsoft_agent_framework): three tools and a middleware that keeps the sources | `pip install agent-framework-skip-the-rest agent-framework-openai` |
| [AI SDK](https://ai-sdk.dev) (TypeScript) | [a small package](ai_sdk): three tools, no MCP client needed | see its readme |

You bring the model, with its own key. In the examples for LangChain, Google ADK, Pydantic AI, Haystack and Microsoft its name stands in one line, `MODEL`: fill it in there, or set the environment variable `MODEL`.

[check.py](check.py) opens the connection of each example and asks one real question without a model: `python check.py strands`. A workflow does that on every change and once a month, with the newest version of each framework. There, [stand_in.py](stand_in.py) also starts those five files whole, each alone in an empty folder, with a stand-in for the model.

Good to know for the instruction of your agent: every price in an answer comes with the maker's page and the day it was last seen there. Tell your agent to pass both on.
