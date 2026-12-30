# agent-framework-skip-the-rest

What software costs for a team, in [Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/) for Python: three function tools, and a middleware that keeps the source of each price. Made by [Skip The Rest](https://skiptherest.com), and not by Microsoft.

```sh
pip install agent-framework-skip-the-rest agent-framework-openai
```

Paste this into a new file, fill in your model and set your key:

```python
"""Skip The Rest in Microsoft Agent Framework. Start: python example.py

pip install agent-framework-skip-the-rest agent-framework-openai
Your key goes in the environment variable OPENAI_API_KEY."""
import asyncio
import os

from agent_framework import Agent
from agent_framework.openai import OpenAIChatClient
from agent_framework_skip_the_rest import PriceSources, software_tools

MODEL = os.getenv("MODEL", "your-model")  # fill in yours


async def ask(question):
    prices = PriceSources(max_age_days=30)
    client = OpenAIChatClient(model=MODEL)  # or any other chat client of the framework
    agent = Agent(client=client, tools=software_tools(), middleware=[prices])
    answer = await agent.run(question)
    return answer.text, prices.sources


if __name__ == "__main__":
    text, sources = asyncio.run(ask("What does Acuity Scheduling cost for 20 people?"))
    print(text)
    for s in sources:
        print(s.tool, s.words, s.page, s.seen)
```

The second package is the client for the model. Another chat client of the framework goes in its place, with its own package.

## The tools

| Tool | What it answers |
| --- | --- |
| `software_cost` | what one named tool costs for so many people: the plan, the sum, the source |
| `find_software` | up to three tools that fit a need and a number of people, with what each lacks |
| `compare_software` | two to four named tools of one kind beside each other |

They only read, need no key, and ask `https://skiptherest.com/api` over HTTPS. What is sent: the words, the names of tools and the number of people. Nothing else.

## The middleware

`PriceSources` reads the tools' own answers, so what it keeps doesn't depend on what the model writes:

- `sources` holds the maker's page, the words on it and the day they were seen, for every price the agent was given. Use it for footnotes or a log.
- An answer with a price that was last seen more than `max_age_days` ago gets a line that asks the model to say so and to name the page to check.

Other tools of your agent pass untouched.

## Good to know

"Not found" means that the maker's own pages don't say it. It isn't a no. Prices are read by a program from the makers' public pages: check the maker's page before you buy.

The tests in `tests/` run a real agent with a stand-in for the model against the live API: `pip install pytest . && pytest`.

Something wrong? Write to hello@skiptherest.com. MIT licence.
