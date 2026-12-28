// PopClip.app/Contents/MacOS/PopClip run popclip/SoftwareCost.popclipext/_test.js test
const axios = require("axios");
const { cost, people } = require("./cost.js");

exports.test = async function () {
  const lines = [];
  for (const [name, n] of [["Toggl", "8"], ["Acuity Scheduling", "3"], ["  jotform ", "1"], ["No Such Tool Here", "5"]]) {
    const a = await cost(axios, name, n);
    if (!a.text || !/^https:\/\/skiptherest\.com/.test(a.page)) throw new Error("wrong answer for " + name);
    lines.push(a.text + " | " + a.page);
  }
  let refused = false;
  try { people("two"); } catch (e) { refused = /^Settings error/.test(e.message); }
  if (!refused) throw new Error("a wrong number was taken");
  return lines.join("\n");
};
