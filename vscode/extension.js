'use strict';
const vscode = require('vscode');
const { SITE, ask, wrongPeople, choices, reason, costPage, findPage } = require('./core');

const SCHEME = 'skip-the-rest';
const pages = new Map();
let count = 0;

async function show(name, text) {
  const uri = vscode.Uri.from({ scheme: SCHEME, path: `/${++count}/${name}.md` });
  pages.set(uri.toString(), text);
  await vscode.commands.executeCommand('markdown.showPreview', uri);
  return text;
}

const waiting = (title, work) => vscode.window.withProgress({ location: vscode.ProgressLocation.Notification, title }, work);

async function howMany(value, context) {
  if (value !== undefined) return wrongPeople(value) ? undefined : Number(value);
  const typed = await vscode.window.showInputBox({
    title: 'How many people will use it?', value: String(context.globalState.get('people', 1)), validateInput: wrongPeople,
  });
  if (typed === undefined) return undefined;
  await context.globalState.update('people', Number(typed));
  return Number(typed);
}

// Both commands also take their answers as arguments, so that a keybinding or a task can ask without a box.
async function cost(context, tool, people) {
  tool = tool || await vscode.window.showInputBox({ title: 'Which tool?', placeHolder: 'its name or its site, such as calendly.com' });
  if (!tool || !tool.trim()) return undefined;
  people = await howMany(people, context);
  if (!people) return undefined;
  let answer = await waiting('Asking skiptherest.com', () => ask('cost', { tool: tool.trim(), people }));
  const same = answer.error ? choices(answer.error) : [];
  if (same.length) {
    const one = await vscode.window.showQuickPick(same, { title: 'More than one tool has that name. Which one?' });
    if (!one) return undefined;
    answer = await waiting('Asking skiptherest.com', () => ask('cost', { tool: one.tool, people }));
  }
  if (answer.error || !answer.name) {
    vscode.window.showInformationMessage(reason(answer.error || 'No answer.'));
    return undefined;
  }
  return show(answer.name.replace(/[\\/]/g, ' '), costPage(answer));
}

async function find(context, words, people) {
  words = words || await vscode.window.showInputBox({ title: 'What does your team need?', placeHolder: 'send invoices, under $30 a month' });
  if (!words || !words.trim()) return undefined;
  people = await howMany(people, context);
  if (!people) return undefined;
  const answer = await waiting('Asking skiptherest.com', () => ask('find', { words: words.trim(), people }));
  if (answer.error) {
    vscode.window.showInformationMessage(reason(answer.error));
    return undefined;
  }
  return show('Which tool fits', findPage(answer));
}

function activate(context) {
  context.subscriptions.push(
    vscode.workspace.registerTextDocumentContentProvider(SCHEME, {
      provideTextDocumentContent: (uri) => pages.get(uri.toString()) || 'Ask again: this answer is no longer kept.',
    }),
    vscode.workspace.onDidCloseTextDocument((doc) => { if (doc.uri.scheme === SCHEME) pages.delete(doc.uri.toString()); }),
    vscode.commands.registerCommand('skipTheRest.cost', (tool, people) => cost(context, tool, people)),
    vscode.commands.registerCommand('skipTheRest.find', (words, people) => find(context, words, people)),
  );
  // Editors that know this part of VS Code offer the server to their agent; the others keep the two commands.
  if (vscode.lm && vscode.lm.registerMcpServerDefinitionProvider && vscode.McpHttpServerDefinition) {
    context.subscriptions.push(vscode.lm.registerMcpServerDefinitionProvider('skipTheRest.server', {
      provideMcpServerDefinitions: () => [new vscode.McpHttpServerDefinition('Skip The Rest', vscode.Uri.parse(SITE + '/mcp'))],
    }));
  }
}

module.exports = { activate, deactivate() {} };
