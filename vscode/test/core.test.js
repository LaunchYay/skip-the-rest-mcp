const test = require('node:test');
const assert = require('node:assert/strict');
const { ask, wrongPeople, choices, reason, costPage, findPage, plain, link } = require('../core');

test('people', () => {
  assert.equal(wrongPeople('5'), undefined);
  for (const no of ['', '0', '-1', '2.5', 'many', '100001']) assert.ok(wrongPeople(no), no);
});
test('a name that several tools have', async () => {
  const d = await ask('cost', { tool: 'zoho', people: 3 });
  const c = choices(d.error);
  assert.ok(c.length > 3);
  assert.ok(c.some((x) => x.tool === 'zoho-books' && x.label === 'Zoho Books'));
  assert.ok(c.every((x) => !/^and |:/.test(x.label)));
  assert.equal((await ask('cost', { tool: c.at(-1).tool, people: 3 })).tool, c.at(-1).tool);
});
test('what a tool costs', async () => {
  const page = costPage(await ask('cost', { tool: 'calendly.com', people: 5 }));
  assert.match(page, /^# Calendly, 5 people/);
  assert.match(page, /calendly\.com\/pricing/);
  assert.match(page, /seen \d{4}/);
});
test('a tool that is missing', async () => {
  const d = await ask('cost', { tool: 'nonexistx', people: 5 });
  assert.equal(choices(d.error).length, 0);
  assert.doesNotMatch(reason(d.error), /submit takes/);
  assert.match(reason(d.error), /for-makers/);
});
test('which tool fits, and a need that is no software', async () => {
  assert.match(findPage(await ask('find', { words: 'send invoices', people: 4 })), /\*\*Take /);
  assert.match(findPage(await ask('find', { words: 'rocket fuel', people: 4 })), /Booking appointments/);
});
test('no connection, no JSON, too many', async () => {
  assert.ok((await ask('cost', {}, async () => { throw new Error('x'); })).error);
  assert.ok((await ask('cost', {}, async () => ({ status: 502, json: async () => JSON.parse('<') }))).error);
  assert.match((await ask('cost', {}, async () => ({ status: 429 }))).error, /minute/);
});
test('text from the web stays text', () => {
  assert.equal(plain('[a](command:x) <b>'), '\\[a\\]\\(command:x\\) \\<b\\>');
  assert.equal(link('command:x'), '');
  assert.equal(link('javascript:alert(1)'), '');
});
