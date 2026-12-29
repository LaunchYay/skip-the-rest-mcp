// Starts a real VS Code with the packed extension's folder and runs suite.js in it.
const { runTests } = require('@vscode/test-electron');
const path = require('node:path');
runTests({
  version: process.env.EDITOR_VERSION || 'stable',
  extensionDevelopmentPath: path.resolve(__dirname, '..'),
  extensionTestsPath: path.resolve(__dirname, 'suite.js'),
}).catch((error) => { console.error(error); process.exit(1); });
