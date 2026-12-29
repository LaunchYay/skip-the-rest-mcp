import assert from 'node:assert/strict';
import { test } from 'node:test';
import { generateText } from 'ai';
import * as mocks from 'ai/test';
import { compareSoftware, findSoftware, softwareCost, softwareTools } from './index.js';

test('a cost comes with the page and the day', async () => {
  const a = await softwareCost.execute({ tool: 'acuity-scheduling', people: 20 }, {});
  assert.equal(a.tool, 'acuity-scheduling');
  assert.match(a.costs.seen_at[0].page, /^https:\/\/acuityscheduling\.com/);
  assert.match(a.costs.seen_at[0].seen, /^\d{4}-\d\d-\d\d$/);
});

test('a tool that is not known gives a reason and no error', async () => {
  const a = await softwareCost.execute({ tool: 'no-such-tool-here', people: 3 }, {});
  assert.equal(a.costs, undefined);
  assert.ok(JSON.stringify(a).length > 20);
});

test('find and compare answer', async () => {
  assert.ok(Object.keys(await findSoftware.execute({ words: 'booking appointments', people: 6 }, {})).length);
  assert.ok(Object.keys(await compareSoftware.execute({ tools: ['acuity-scheduling', 'booksy'], people: 6 }, {})).length);
});

test('an abort reaches the question', async () => {
  await assert.rejects(softwareCost.execute({ tool: 'odoo', people: 2 }, { abortSignal: AbortSignal.abort() }));
});

test('the AI SDK calls the tool when a model asks for it', async () => {
  const name = Object.keys(mocks).filter(k => /^MockLanguageModelV\d+$/.test(k)).sort().at(-1);
  const model = new mocks[name]({
    doGenerate: async () => ({
      content: [{ type: 'tool-call', toolCallId: '1', toolName: 'softwareCost', input: '{"tool":"acuity-scheduling","people":20}' }],
      finishReason: { unified: 'tool-calls', raw: undefined },
      usage: { inputTokens: { total: 1 }, outputTokens: { total: 1 } },
      warnings: [],
    }),
  });
  const { toolResults } = await generateText({ model, prompt: 'What does Acuity Scheduling cost for 20 people?', tools: softwareTools });
  assert.equal(toolResults[0].output.tool, 'acuity-scheduling');
});
