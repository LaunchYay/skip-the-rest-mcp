import asyncio
import json

import httpx
import pytest
from langchain_core.tools import BaseTool

from langchain_skip_the_rest import CompareSoftware, FindSoftware, SkipTheRestToolkit, SoftwareCost


def answers(monkeypatch, status=200, body='{"ok": true}'):
    seen = []

    def handle(self, request):
        seen.append(request)
        return httpx.Response(status, text=body, request=request)

    async def ahandle(self, request):
        return handle(self, request)

    monkeypatch.setattr(httpx.HTTPTransport, "handle_request", handle)
    monkeypatch.setattr(httpx.AsyncHTTPTransport, "handle_async_request", ahandle)
    return seen


def test_toolkit_gives_three_described_tools():
    tools = SkipTheRestToolkit().get_tools()
    assert [t.name for t in tools] == ["software_cost", "find_software", "compare_software"]
    assert all(isinstance(t, BaseTool) and t.description and t.args for t in tools)


def test_what_is_sent(monkeypatch):
    seen = answers(monkeypatch)
    SoftwareCost().invoke({"tool": "calendly", "people": 10})
    FindSoftware().invoke({"words": "bookings for a salon"})
    asyncio.run(CompareSoftware().ainvoke({"tools": ["calendly", "booksy"], "people": 3}))
    assert [r.url.path for r in seen] == ["/api/cost", "/api/find", "/api/compare"]
    assert dict(seen[0].url.params) == {"tool": "calendly", "people": "10"}
    assert dict(seen[1].url.params) == {"words": "bookings for a salon"}
    assert dict(seen[2].url.params) == {"tools": "calendly,booksy", "people": "3"}


def test_a_no_reaches_the_model(monkeypatch):
    answers(monkeypatch, 404, '{"error": "We don\'t have nope."}')
    assert "We don't have nope" in SoftwareCost().invoke({"tool": "nope", "people": 1})


def test_no_answer_is_text_and_no_crash(monkeypatch):
    answers(monkeypatch, 503, "down")
    assert "no answer now" in SoftwareCost().invoke({"tool": "calendly", "people": 1})
    assert "no answer now" in asyncio.run(SoftwareCost().ainvoke({"tool": "calendly", "people": 1}))


def test_wrong_numbers_are_refused():
    with pytest.raises(ValueError):
        SoftwareCost().invoke({"tool": "calendly", "people": 0})


@pytest.mark.live
def test_live():
    for tool, question in ((SoftwareCost(), {"tool": "calendly", "people": 10}),
                           (FindSoftware(), {"words": "booking appointments", "people": 6}),
                           (CompareSoftware(), {"tools": ["calendly", "acuity scheduling"], "people": 6})):
        data = json.loads(tool.invoke(question))
        assert "error" not in data, data
        assert "skiptherest.com" in json.dumps(data)
