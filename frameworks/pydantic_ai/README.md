# pydantic-ai-skip-the-rest

What online software costs for a team, as a capability for [Pydantic AI](https://pydantic.dev/docs/ai/). Your agent answers with today's price, the maker's own page and the day the price was seen there, instead of with what a model remembers.

```sh
pip install pydantic-ai-skip-the-rest
```

```python
from pydantic_ai import Agent
from pydantic_ai_skip_the_rest import SoftwareCosts

agent = Agent('openai:gpt-5', capabilities=[SoftwareCosts(people=12)])
print(agent.run_sync('What would Calendly cost us, and is Acuity Scheduling cheaper?').output)
```

| Tool | What it answers |
|---|---|
| `software_cost` | what one named tool costs for so many people: the plan, the sum, the page and the day |
| `find_software` | up to three tools that fit a need, a number of people and a budget |
| `compare_software` | two to four tools of one kind beside each other |

- `people` is the size of your team, for questions that name no number. Leave it out when it differs.
- The capability adds a short instruction: use the tools for prices, and pass on the page and the day.
- `SoftwareCosts().get_toolset()` gives the three tools alone.
- It works in [agent specs](https://pydantic.dev/docs/ai/agent-spec/): `Agent.from_spec(..., custom_capability_types=[SoftwareCosts])`.
- A name that isn't known goes back to the model with names that come close.

It asks the public API of [Skip The Rest](https://skiptherest.com/api). No key and no account. It sends the words, the names and the number of people that the model gives it, and nothing else. The prices are for small teams that buy online; a tool that gives its price only on request has none.

Made by [Skip The Rest](https://skiptherest.com). MIT licence.
