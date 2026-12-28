# Skip The Rest for Dify

Find software for a small team, and what it costs for your number of people.

[Skip The Rest](https://skiptherest.com) is a software directory that reads prices on the makers' own pages. Each price in an answer comes with that page and the day it was last seen there. This plugin is made by Skip The Rest and asks its public [API](https://skiptherest.com/api).

- Source: https://github.com/LaunchYay/skip-the-rest-mcp/tree/main/dify
- Privacy: [PRIVACY.md](PRIVACY.md)

## Set up

1. Install the plugin from the Dify Marketplace.
2. Add its tools to an Agent, a Chatflow or a Workflow.

## Required APIs and credentials

The plugin asks the public API of Skip The Rest. It needs no API key, no credentials and no account.

## Connection requirements

Your Dify needs to reach https://skiptherest.com over HTTPS. Nothing else. For many questions at once, wait a moment between them.

## Tools

| Tool | You give | You get |
|---|---|---|
| **Find software** | what you need, how many people | the few tools that fit, and what each costs for you |
| **What it costs** | one tool, how many people | the sum, the plan, the maker's page and the day the price was seen |
| **Compare tools** | two to four names, how many people | them beside each other |

Each tool returns a short text, and the whole answer as JSON for the next step of a workflow.

Things to ask an agent that has them:

- "What would Acuity Scheduling cost for 20 people?"
- "Find invoicing software for a team of four."
- "Compare Toggl and Clockify for eight people."

## Good to know

- A price is in the money that its maker asks. It isn't converted.
- A price can be some days old. The day stands beside it; the maker's page counts.
- When nothing was found on a maker's site, that isn't a no. Ask the maker to be sure.

Something wrong or missing? Open an issue at https://github.com/LaunchYay/skip-the-rest-mcp/issues.
