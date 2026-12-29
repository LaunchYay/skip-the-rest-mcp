# skip-the-rest-ai-sdk

What online software costs for a team, as tools for the [AI SDK](https://ai-sdk.dev). Every price comes with the maker's own page and the day it was last seen there. No account and no key.

Made by [Skip The Rest](https://skiptherest.com). It asks our public API, https://skiptherest.com/api.

```ts
import { generateText, isStepCount } from 'ai';
import { softwareTools } from 'skip-the-rest-ai-sdk';

const { text } = await generateText({
  model: 'openai/gpt-5-mini',
  prompt: 'What does Acuity Scheduling cost for 20 people, and where does that stand?',
  tools: softwareTools,
  stopWhen: isStepCount(3),
});

console.log(text);
```

| Tool | What it answers |
| --- | --- |
| `softwareCost` | what one named tool costs for so many people: the plan, the sum, the page, the day |
| `findSoftware` | up to three tools that fit a need, a number of people and a budget |
| `compareSoftware` | two to four tools of one kind beside each other |

Use all three with `softwareTools`, or import the one you need.

Good to know: a sum is in the money that the maker asks, it isn't converted. When something wasn't found on the maker's site, that isn't a no.

What it sends: the words, the tool names and the number of people in the question. Nothing else from your app.

MIT licence.
