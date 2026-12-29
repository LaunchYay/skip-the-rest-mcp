"""What software costs for a team, in Microsoft Agent Framework.

Three function tools ask the public API of https://skiptherest.com, without a key.
`PriceSources` is a function middleware that keeps the source and the day of every price
an agent was given, and marks prices that were last seen too long ago.
"""
from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import date
from typing import Annotated, Any

import httpx
from agent_framework import Content, FunctionInvocationContext, FunctionMiddleware, FunctionTool, tool

__all__ = ["PriceSources", "Source", "compare_software", "find_software", "software_cost", "software_tools"]
API = "https://skiptherest.com/api/"


async def _ask(path: str, **question: Any) -> str:
    question = {k: v for k, v in question.items() if v is not None}
    async with httpx.AsyncClient(timeout=30, headers={"User-Agent": "agent-framework-skip-the-rest/0.1.0"}) as web:
        answer = await web.get(API + path, params=question)
    if answer.status_code >= 500:
        answer.raise_for_status()
    return answer.text  # a no (4xx) comes with a reason that the model can use


@tool
async def software_cost(
    tool: Annotated[str, "name or site of one tool, such as Acuity Scheduling"],
    people: Annotated[int, "how many people will use it"],
) -> str:
    """What one named tool costs for so many people: the plan, the sum, the maker's page and the day the price was seen."""
    return await _ask("cost", tool=tool, people=people)


@tool
async def find_software(
    words: Annotated[str, "what the team needs, as they would say it, with a budget if there is one"],
    people: Annotated[int | None, "how many people will use it"] = None,
) -> str:
    """Up to three online tools that fit a need and a number of people, with what each costs and what it lacks."""
    return await _ask("find", words=words, people=people)


@tool
async def compare_software(
    tools: Annotated[list[str], "two to four tools of one kind, by name"],
    people: Annotated[int | None, "how many people will use it"] = None,
) -> str:
    """Two to four named tools of one kind beside each other, for so many people."""
    return await _ask("compare", tools=",".join(tools), people=people)


def software_tools() -> list[FunctionTool]:
    """The three tools, for `Agent(tools=...)`."""
    return [software_cost, find_software, compare_software]


@dataclass(frozen=True)
class Source:
    """Where a price stands, taken from the tool's answer and not from the words of a model."""

    tool: str
    page: str
    words: str
    seen: date


class PriceSources(FunctionMiddleware):
    """Keeps the sources of all prices in `sources`, and marks answers with old ones.

    An answer that holds a price last seen more than `max_age_days` ago gets a line that tells the
    model to have it checked at the maker's page. Other tools of the agent pass untouched.
    """

    def __init__(self, max_age_days: int = 30) -> None:
        self.max_age_days = max_age_days
        self.sources: list[Source] = []

    async def process(self, context: FunctionInvocationContext, call_next: Any) -> None:
        await call_next()
        if context.function.name not in {t.name for t in software_tools()}:
            return
        result = context.result
        text = result if isinstance(result, str) else "".join(getattr(c, "text", None) or "" for c in result or [])
        try:
            found = _sources(json.loads(text), "")
        except ValueError:
            return
        self.sources += [s for s in dict.fromkeys(found) if s not in self.sources]
        old = [s for s in dict.fromkeys(found) if (date.today() - s.seen).days > self.max_age_days]
        if old:
            pages = ", ".join(sorted({f"{s.page} (seen {s.seen})" for s in old}))
            note = f"\nSome prices here were last seen more than {self.max_age_days} days ago. Say so, and name the page to check: {pages}"
            context.result = result + note if isinstance(result, str) else [*result, Content.from_text(note)]


def _sources(node: Any, name: str) -> list[Source]:
    out: list[Source] = []
    if isinstance(node, dict):
        name = node.get("name") if isinstance(node.get("name"), str) else name
        for s in node.get("seen_at") or []:
            if isinstance(s, dict) and s.get("page") and s.get("seen"):
                out.append(Source(name, s["page"], s.get("words", ""), date.fromisoformat(s["seen"][:10])))
        for key, value in node.items():
            if key != "seen_at":
                out += _sources(value, name)
    elif isinstance(node, list):
        for value in node:
            out += _sources(value, name)
    return out
