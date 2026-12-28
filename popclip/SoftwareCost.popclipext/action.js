const axios = require("axios");
const { cost } = require("./cost.js");

const answer = await cost(axios, popclip.input.matchedText || popclip.input.text, popclip.options.people);
if (popclip.modifiers.shift) {
  popclip.openUrl(answer.page);
} else {
  popclip.showText(answer.text);
}
