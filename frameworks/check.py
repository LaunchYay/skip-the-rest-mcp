"""Opens the connection of each example and asks one question, without a language model."""
import asyncio
import inspect
import sys

ASK = {"tool": "acuity-scheduling", "people": 20}


async def langchain():
    from langchain_agent import skip_the_rest
    tools = {t.name: t for t in await skip_the_rest.get_tools()}
    return sorted(tools), str(await tools["get_software_cost"].ainvoke(ASK))


def strands():
    from strands_agents import skip_the_rest
    with skip_the_rest:
        names = sorted(t.tool_name for t in skip_the_rest.list_tools_sync())
        return names, str(skip_the_rest.call_tool_sync("1", "get_software_cost", ASK))


async def adk():
    from google_adk.agent import skip_the_rest
    tools = {t.name: t for t in await skip_the_rest.get_tools()}
    answer = str(await tools["get_software_cost"].run_async(args=ASK, tool_context=None))
    await skip_the_rest.close()
    return sorted(tools), answer


async def pydantic():
    from pydantic_ai_agent import skip_the_rest
    async with skip_the_rest:
        return sorted(t.name for t in await skip_the_rest.list_tools()), str(await skip_the_rest.direct_call_tool("get_software_cost", ASK))


async def openai():
    from agents.mcp import MCPServerStreamableHttp
    import openai_agents  # noqa: F401
    async with MCPServerStreamableHttp(params={"url": "https://skiptherest.com/mcp"}) as s:
        return sorted(t.name for t in await s.list_tools()), str(await s.call_tool("get_software_cost", ASK))


def haystack():
    from haystack_agent import skip_the_rest
    try:
        tools = {t.name: t for t in skip_the_rest}
        return sorted(tools), str(tools["get_software_cost"].invoke(**ASK))
    finally:
        skip_the_rest.close()


f = globals()[sys.argv[1]]
names, answer = asyncio.run(f()) if inspect.iscoroutinefunction(f) else f()
print(names)
print(answer[:600])
assert "get_software_cost" in names
