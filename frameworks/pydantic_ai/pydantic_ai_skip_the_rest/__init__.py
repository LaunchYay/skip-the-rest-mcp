"""What online software costs for a team, as a Pydantic AI capability.

Its three tools ask the public API of https://skiptherest.com, without a key. They send the
words, the names and the number of people that the model gives them, and nothing else.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Annotated, Any

import httpx
from pydantic import Field
from pydantic_ai import FunctionToolset, ModelRetry
from pydantic_ai.capabilities import AbstractCapability

__all__ = ['SoftwareCosts']

People = Annotated[int, Field(ge=1, description='how many people will use it')]


@dataclass
class SoftwareCosts(AbstractCapability[Any]):
    """Tools for prices of online software, with the page and the day behind each price."""

    people: int | None = None
    """The size of the team, for questions that name no number."""

    timeout: float = 30.0
    base_url: str = 'https://skiptherest.com/api/'
    id: str | None = 'software_costs'
    description: str | None = 'What online software costs for a team, which tool fits, and how two to four compare.'

    def get_instructions(self) -> str:
        """Tell the model to pass the source on, and the size of the team when it is known."""
        words = (
            'For what online software costs, use software_cost, find_software and compare_software, not your memory: '
            "prices change. Give the maker's page and the day the price was seen with each price you name."
        )
        return f'{words} The team has {self.people} people, unless the question says otherwise.' if self.people else words

    def get_toolset(self) -> FunctionToolset[Any]:
        """The three tools, for an agent that wants them without the instructions."""

        async def software_cost(
            tool: Annotated[str, Field(description='name or site of one tool, such as Acuity Scheduling')], people: People
        ) -> dict[str, Any]:
            """What one named online tool costs for so many people: the plan, the sum, the maker's page and the day the price was seen there."""
            return await self._ask('cost', tool=tool, people=people)

        async def find_software(
            words: Annotated[
                str, Field(description='what the team needs, as they would say it, with a budget if there is one')
            ],
            people: People | None = None,
        ) -> dict[str, Any]:
            """Up to three online tools that fit a need and a number of people, with what each costs, why it fits and what it lacks."""
            return await self._ask('find', words=words, people=people or self.people)

        async def compare_software(
            tools: Annotated[
                list[str], Field(min_length=2, max_length=4, description='two to four tools of one kind, by name')
            ],
            people: People | None = None,
        ) -> dict[str, Any]:
            """Two to four named online tools of one kind beside each other, for so many people."""
            return await self._ask('compare', tools=','.join(tools), people=people or self.people)

        return FunctionToolset([software_cost, find_software, compare_software], id=self.id)

    async def _ask(self, path: str, **question: Any) -> dict[str, Any]:
        params = {k: v for k, v in question.items() if v is not None}
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as web:
                answer = await web.get(
                    self.base_url + path, params=params, headers={'User-Agent': 'pydantic-ai-skip-the-rest/0.1.0'}
                )
        except httpx.HTTPError as e:
            return {'error': f'skiptherest.com could not be reached ({type(e).__name__}).'}
        if answer.status_code >= 500 or answer.status_code == 429:
            return {'error': f'skiptherest.com gives no answer now (status {answer.status_code}).'}
        if answer.status_code >= 400:
            raise ModelRetry(answer.text)  # it says why, for instance which names come close
        return answer.json()
