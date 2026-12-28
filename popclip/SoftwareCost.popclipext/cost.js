// Asks the public API of https://skiptherest.com, which needs no key.
// What is sent: the name that was selected and the number of people. Nothing else.
const SITE = "https://skiptherest.com";

function people(value) {
  const n = Number(String(value === undefined ? "" : value).trim() || "1");
  if (!(n >= 1) || n > 100000 || Math.floor(n) !== n) {
    throw new Error("Settings error: the number of people must be a whole number from 1 up.");
  }
  return n;
}

// "Acuity Scheduling" and "acuity-scheduling" both work
function slug(name) {
  return String(name).toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
}

// one short line for the bar, and the page that explains it
async function cost(axios, name, howMany) {
  const n = people(howMany);
  const tool = slug(name);
  if (!tool) return { text: "Select the name of a tool.", page: SITE };
  const response = await axios.get(SITE + "/api/cost", {
    params: { tool: tool, people: n },
    timeout: 10000,
    validateStatus: () => true,
  });
  if (response.status === 429) return { text: "Too many questions at once. Try again in a minute.", page: SITE };
  const answer = response.data;
  if (!answer || typeof answer !== "object") return { text: "skiptherest.com gave no answer. Try again later.", page: SITE };
  if (answer.error || !answer.name) {
    return { text: "Skip The Rest doesn't have \u201c" + String(name).trim() + "\u201d.", page: SITE + "/kinds" };
  }
  const costs = answer.costs || {};
  const who = n === 1 ? "1 person" : n + " people";
  const plan = costs.plan && costs.says !== "free" ? " (" + costs.plan + ")" : "";
  return {
    text: answer.name + ", " + who + ": " + (costs.says || "no price found") + plan,
    page: answer.page || SITE,
  };
}

module.exports = { cost, people, slug };
