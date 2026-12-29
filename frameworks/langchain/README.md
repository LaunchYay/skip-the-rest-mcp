# langchain-skip-the-rest

Three [LangChain](https://docs.langchain.com) tools that know what online software costs for a team. Every price comes with the maker's own page and the day it was last seen there. No key, no account.

```sh
pip install langchain-skip-the-rest langchain langchain-openai
```

```python
from langchain.agents import create_agent
from langchain_skip_the_rest import SkipTheRestToolkit

agent = create_agent("openai:gpt-5", tools=SkipTheRestToolkit().get_tools())
answer = agent.invoke({"messages": [{"role": "user", "content": "Which booking tool fits a salon with 6 people?"}]})
print(answer["messages"][-1].content)
```

| Tool | Class | Answers |
|---|---|---|
| `software_cost` | `SoftwareCost` | what one named tool costs for so many people |
| `find_software` | `FindSoftware` | up to three tools that fit a need and a number of people |
| `compare_software` | `CompareSoftware` | two to four tools of one kind beside each other |

Without a model:

```python
from langchain_skip_the_rest import SoftwareCost

print(SoftwareCost().invoke({"tool": "calendly", "people": 10}))
```

The tools work with `invoke` and `ainvoke`. When the site gives no answer the model gets that as text, so the agent goes on.

**What it sends:** the words, names and numbers that the model fills in, to `https://skiptherest.com/api/`. Nothing else. The API is described at [skiptherest.com/api](https://skiptherest.com/api).

The prices are for small teams that buy online, in the money that the maker asks. A price is looked at again every 30 days, so pass the day on with it.

Made by [Skip The Rest](https://skiptherest.com). MIT licence.
