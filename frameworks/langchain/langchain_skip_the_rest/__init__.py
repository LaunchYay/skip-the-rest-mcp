"""What software costs for a team, as LangChain tools.

Three tools ask the public API of https://skiptherest.com, without a key. They send the
words, the names and the number of people that the model gives them, and nothing else.
"""
from __future__ import annotations

from typing import Any

import httpx
from langchain_core.tools import BaseTool, BaseToolkit, ToolException
from pydantic import BaseModel, Field

__all__ = ["CompareSoftware", "FindSoftware", "SkipTheRestToolkit", "SoftwareCost"]
_AGENT = {"User-Agent": "langchain-skip-the-rest/0.1.0"}


class _Ask(BaseTool):
    """One question to the API. A no (4xx) comes back as text, with a reason that the model can use."""

    path: str
    base_url: str = "https://skiptherest.com/api/"
    timeout: float = 30.0
    handle_tool_error: bool = True

    def _request(self, question: dict[str, Any]) -> dict[str, Any]:
        params = {k: ",".join(v) if isinstance(v, list) else v for k, v in question.items() if v is not None}
        return {"url": self.base_url + self.path, "params": params, "headers": _AGENT, "timeout": self.timeout}

    @staticmethod
    def _read(answer: httpx.Response) -> str:
        if answer.status_code >= 500:
            raise ToolException(f"skiptherest.com gives no answer now (status {answer.status_code}).")
        return answer.text

    def _run(self, run_manager: Any = None, **question: Any) -> str:
        try:
            return self._read(httpx.get(**self._request(question)))
        except httpx.HTTPError as e:
            raise ToolException(f"skiptherest.com could not be reached ({type(e).__name__}).") from e

    async def _arun(self, run_manager: Any = None, **question: Any) -> str:
        try:
            async with httpx.AsyncClient() as web:
                return self._read(await web.get(**self._request(question)))
        except httpx.HTTPError as e:
            raise ToolException(f"skiptherest.com could not be reached ({type(e).__name__}).") from e


class _Cost(BaseModel):
    tool: str = Field(description="name or site of one tool, such as Acuity Scheduling")
    people: int = Field(ge=1, description="how many people will use it")


class _Find(BaseModel):
    words: str = Field(description="what the team needs, as they would say it, with a budget if there is one")
    people: int | None = Field(default=None, ge=1, description="how many people will use it")


class _Compare(BaseModel):
    tools: list[str] = Field(min_length=2, max_length=4, description="two to four tools of one kind, by name")
    people: int | None = Field(default=None, ge=1, description="how many people will use it")


class SoftwareCost(_Ask):
    name: str = "software_cost"
    path: str = "cost"
    args_schema: type[BaseModel] = _Cost
    description: str = (
        "What one named online tool costs for so many people: the plan, the sum, the maker's page "
        "and the day the price was seen there. Pass the page and the day on with the price."
    )


class FindSoftware(_Ask):
    name: str = "find_software"
    path: str = "find"
    args_schema: type[BaseModel] = _Find
    description: str = (
        "Up to three online tools that fit a need and a number of people, with what each costs, "
        "why it fits and what it lacks."
    )


class CompareSoftware(_Ask):
    name: str = "compare_software"
    path: str = "compare"
    args_schema: type[BaseModel] = _Compare
    description: str = "Two to four named online tools of one kind beside each other, for so many people."


class SkipTheRestToolkit(BaseToolkit):
    """The three tools together: `SkipTheRestToolkit().get_tools()`."""

    def get_tools(self) -> list[BaseTool]:
        return [SoftwareCost(), FindSoftware(), CompareSoftware()]
