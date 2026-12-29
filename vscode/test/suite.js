const vscode = require('vscode');
const assert = require('node:assert/strict');
const { execFileSync } = require('node:child_process');
const wait = (ms) => new Promise((done) => setTimeout(done, ms));
const picture = (name) => { if (process.env.SHOTS) try { execFileSync('import', ['-window', 'root', `${process.env.SHOTS}/${name}.png`]); } catch (e) { console.log('no picture', e.message); } };
exports.run = async () => {
  console.log('VS Code', vscode.version);
  const one = vscode.extensions.getExtension('skiptherest.skip-the-rest');
  await one.activate();
  const cost = await vscode.commands.executeCommand('skipTheRest.cost', 'calendly.com', 5);
  assert.match(cost, /^# Calendly, 5 people/);
  await wait(5000);
  const tab = vscode.window.tabGroups.activeTabGroup.activeTab;
  console.log('open:', tab && tab.label);
  assert.match(tab.label, /Calendly/);
  picture('cost');
  assert.match(await vscode.commands.executeCommand('skipTheRest.find', 'send invoices', 4), /Take /);
  await wait(4000);
  picture('find');
  const agent = Boolean(vscode.lm && vscode.lm.registerMcpServerDefinitionProvider);
  console.log('server for the agent:', agent);
  if (agent) {
    vscode.commands.executeCommand('workbench.mcp.listServer');
    await wait(5000);
    picture('servers');
    await vscode.commands.executeCommand('workbench.action.closeQuickOpen');
  }
};
