// Asks the public API of https://skiptherest.com, which needs no key.
// What is sent: the words you typed and the number of people. Nothing else.
'use strict';
const SITE = 'https://skiptherest.com';

/** One question to the API. A no comes back as { error }, with the reason. */
async function ask(path, question, get = fetch) {
  const url = new URL('/api/' + path, SITE);
  for (const [name, value] of Object.entries(question)) url.searchParams.set(name, String(value));
  let answer;
  try {
    answer = await get(url, { headers: { 'User-Agent': 'skip-the-rest-vscode/0.1.0' }, signal: AbortSignal.timeout(20000) });
  } catch {
    return { error: "Couldn't reach skiptherest.com. Try again later." };
  }
  if (answer.status === 429) return { error: 'Too many questions in one minute. Wait a moment and ask again.' };
  try {
    const data = await answer.json();
    if (data && typeof data === 'object') return data;
  } catch { /* not JSON: said below */ }
  return { error: 'skiptherest.com gave no answer. Try again later.' };
}

/** What is wrong with a number of people, or undefined when it is right. */
function wrongPeople(value) {
  const n = Number(String(value).trim());
  return Number.isInteger(n) && n >= 1 && n <= 100000 ? undefined : 'A whole number from 1 up.';
}

/** Tools that share the name you typed: the API names them as "Zoho Books (zoho-books, in invoices-and-books)". */
function choices(error) {
  const found = [];
  for (const m of String(error).matchAll(/([^,():]+?) \(([a-z0-9-]+), in ([a-z0-9-]+)\)/g)) {
    found.push({ label: m[1].replace(/^\s*and /, '').trim(), description: m[3].replace(/-/g, ' '), tool: m[2] });
  }
  return found;
}

/** The reason of a no, in words for a person. The API's hint names a tool that only assistants have. */
function reason(error) {
  return String(error).replace(/\s*submit takes one that is missing[^.]*\./, ' Its maker can hand it in at ' + SITE + '/for-makers.');
}

// Text from the web is shown as text: nothing in it may turn into a link, a picture or a heading.
const plain = (text) => String(text ?? '').replace(/\s+/g, ' ').trim().replace(/[\\`*_{}[\]()#+\-!|<>~$&]/g, (c) => '\\' + c).replace(/:\/\//g, ':\u200b//');
const link = (address) => {
  let url;
  try { url = new URL(address); } catch { return ''; }
  return url.protocol === 'https:' || url.protocol === 'http:' ? `[${plain(url.host + (url.pathname === '/' ? '' : url.pathname))}](<${url.href.replace(/[<>\s]/g, encodeURIComponent)}>)` : '';
};

function sources(costs) {
  const seen = new Set();
  const lines = [];
  for (const s of (costs && costs.seen_at) || []) {
    const page = s.page && link(s.page);
    if (!page || seen.has(s.page)) continue;
    seen.add(s.page);
    lines.push(`- Price from ${page}` + (s.seen ? `, seen ${plain(s.seen)}` : ''));
  }
  return lines;
}

function costPage(d) {
  const costs = d.costs || {};
  const out = [`# ${plain(d.name)}, ${plain(d.for)}`, '', `**${plain(costs.says || 'no price found')}**`, ''];
  if (costs.how) out.push(plain(costs.how), '');
  out.push(...sources(costs), '');
  const others = d.with_more_or_less || [];
  if (others.length) {
    out.push('| People | Cost | Plan |', '| --- | --- | --- |');
    for (const o of others) out.push(`| ${plain(o.for)} | ${plain(o.costs)} | ${plain(o.plan)} |`);
    out.push('');
  }
  if (d.page) out.push(`What it lacks, and who should leave it: ${link(d.page)}`, '');
  return out.join('\n');
}

function findPage(d) {
  const out = ['# Which tool fits', '', plain(d.says), ''];
  if (d.answer) out.push(`**${plain(d.answer)}**`, '');
  for (const t of d.first || []) {
    out.push(`## ${plain(t.name)}`, '', plain(t.is), '');
    if (t.costs) out.push(`**${plain(t.costs.says || 'no price found')}**` + (t.costs.plan ? `, plan: ${plain(t.costs.plan)}` : ''), '', ...sources(t.costs), '');
    if (t.page) out.push(link(t.page), '');
  }
  if (!(d.first || []).length && d.kinds) {
    for (const k of d.kinds) out.push(`- **${plain(k.name)}**: ${plain(k.is)}`);
    out.push('');
  }
  const rest = d.others_that_fit || [];
  if (rest.length) {
    out.push('## Also fit', '');
    for (const t of rest) out.push(`- ${plain(t.name)}: ${plain(t.costs || 'no price found')}`);
    out.push('');
  }
  if (d.page) out.push(`All of it: ${link(d.page)}`, '');
  return out.join('\n');
}

module.exports = { SITE, ask, wrongPeople, choices, reason, costPage, findPage, plain, link };
