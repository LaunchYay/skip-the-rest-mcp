"""Runs a real agent with a stand-in for the model: it calls one tool, then repeats what it got."""
import asyncio

from agent_framework import (Agent, BaseChatClient, ChatResponse, Content, FunctionInvocationLayer, Message)

from agent_framework_skip_the_rest import PriceSources, software_tools


class StandIn(FunctionInvocationLayer, BaseChatClient):
    def __init__(self, name, arguments):
        super().__init__()
        self.call = (name, arguments)

    def _inner_get_response(self, *, messages, stream, options, **kwargs):
        async def answer():
            got = [c for m in messages for c in m.contents if c.type == "function_result"]
            if not got:
                call = Content.from_function_call(call_id="1", name=self.call[0], arguments=self.call[1])
                return ChatResponse(messages=[Message(role="assistant", contents=[call])])
            return ChatResponse(messages=[Message(role="assistant", contents=[Content.from_text(str(got[-1].result))])])
        return answer()


def run(name, arguments, **options):
    keep = PriceSources(**options)
    agent = Agent(client=StandIn(name, arguments), tools=software_tools(), middleware=[keep])
    return asyncio.run(agent.run("go")).text, keep.sources


def test_cost():
    text, sources = run("software_cost", {"tool": "acuity-scheduling", "people": 20})
    assert "a_month" in text and "Some prices" not in text
    assert any(s.page.startswith("https://acuityscheduling.com") and s.tool == "Acuity Scheduling" for s in sources)


def test_old_price_is_marked():
    text, _ = run("software_cost", {"tool": "acuity-scheduling", "people": 20}, max_age_days=-1)
    assert "Some prices" in text and "acuityscheduling.com" in text


def test_find():
    text, sources = run("find_software", {"words": "booking for a salon", "people": 6})
    assert "name" in text and sources


def test_compare():
    text, _ = run("compare_software", {"tools": ["acuity-scheduling", "booksy"], "people": 5})
    assert "Booksy" in text


def test_unknown_tool_gives_a_reason():
    text, sources = run("software_cost", {"tool": "no-such-tool-at-all", "people": 5})
    assert text and not sources
