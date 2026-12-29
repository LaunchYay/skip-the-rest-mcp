import { tool } from 'ai';
import { z } from 'zod';

const API = 'https://skiptherest.com/api/';

async function ask(path, question, abortSignal) {
  const url = new URL(path, API);
  for (const [name, value] of Object.entries(question)) if (value != null) url.searchParams.set(name, String(value));
  const limit = AbortSignal.timeout(30_000);
  const answer = await fetch(url, {
    headers: { 'User-Agent': 'skip-the-rest-ai-sdk/0.1.0' },
    signal: abortSignal ? AbortSignal.any([abortSignal, limit]) : limit,
  });
  if (answer.status >= 500) throw new Error(`skiptherest.com answered ${answer.status}`);
  return answer.json(); // a no (4xx) comes with a reason that the model can use
}

/** What one named tool costs for so many people: the plan, the sum, the maker's page and the day the price was seen. */
export const softwareCost = tool({
  description:
    "What one named software tool costs for a number of people: the plan, the sum, the maker's own page and the day the price was seen there. Pass the page and the day on with the price.",
  inputSchema: z.object({
    tool: z.string().describe('name or site of one tool, such as Acuity Scheduling'),
    people: z.number().int().min(1).describe('how many people will use it'),
  }),
  execute: ({ tool, people }, { abortSignal } = {}) => ask('cost', { tool, people }, abortSignal),
});

/** Up to three online tools that fit a need and a number of people. */
export const findSoftware = tool({
  description:
    'Up to three online tools that fit what a team needs and how many people it has, with what each costs and what it lacks.',
  inputSchema: z.object({
    words: z.string().describe('what the team needs, as they would say it, with a budget if there is one'),
    people: z.number().int().min(1).optional().describe('how many people will use it'),
  }),
  execute: ({ words, people }, { abortSignal } = {}) => ask('find', { words, people }, abortSignal),
});

/** Two to four named tools of one kind beside each other. */
export const compareSoftware = tool({
  description: 'Two to four named tools of one kind beside each other, for a number of people.',
  inputSchema: z.object({
    tools: z.array(z.string()).min(2).max(4).describe('two to four tools of one kind, by name'),
    people: z.number().int().min(1).optional().describe('how many people will use it'),
  }),
  execute: ({ tools, people }, { abortSignal } = {}) => ask('compare', { tools: tools.join(','), people }, abortSignal),
});

/** The three tools together, for `tools` in generateText, streamText or an agent. */
export const softwareTools = { softwareCost, findSoftware, compareSoftware };
