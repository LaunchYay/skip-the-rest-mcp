# Skip The Rest: MCP server

Find software for small teams and what it costs for your headcount, with the source of each price.

[Skip The Rest](https://skiptherest.com) answers which online software fits a kind of work, a number of people and a budget. Your assistant can ask the same questions through this server. Each price and fact comes with the maker's own page and the day it was last seen there.

- Address: `https://skiptherest.com/mcp`
- Kind: remote, streamable HTTP. Nothing to install or run.
- No key, no account.
- Docs: https://skiptherest.com/api
- Official registry name: `com.skiptherest/find-software`

This repository holds the description of the server and the settings to add it. The code of the site isn't here.

## Add it

**Claude Code**

```sh
claude mcp add --transport http skip-the-rest https://skiptherest.com/mcp
```

or as a plugin, which brings the server and the skill below:

```sh
claude plugin marketplace add LaunchYay/skip-the-rest-mcp
claude plugin install skip-the-rest@skip-the-rest
```

**Gemini CLI**

```sh
gemini extensions install https://github.com/LaunchYay/skip-the-rest-mcp
```

or only the server:

```sh
gemini mcp add --transport http skip-the-rest https://skiptherest.com/mcp
```

**Cursor** (`~/.cursor/mcp.json`, or `.cursor/mcp.json` in your project)

```json
{
  "mcpServers": {
    "skip-the-rest": {
      "url": "https://skiptherest.com/mcp"
    }
  }
}
```

**VS Code** (`.vscode/mcp.json`)

```json
{
  "servers": {
    "skip-the-rest": {
      "type": "http",
      "url": "https://skiptherest.com/mcp"
    }
  }
}
```

**Cline** (`cline_mcp_settings.json`)

```json
{
  "mcpServers": {
    "skip-the-rest": {
      "type": "streamableHttp",
      "url": "https://skiptherest.com/mcp"
    }
  }
}
```

Any other client that takes a remote server by its address works the same way.

## The skill

[`skills/find-team-software`](skills/find-team-software/SKILL.md) is an Agent Skill for assistants that read `SKILL.md`. It shows when to ask Skip The Rest, how to ask over plain HTTP, and how to give the answer with its source and day. It needs no server settings.

```sh
npx skills add LaunchYay/skip-the-rest-mcp
```

## What you can ask

- "Which booking tool fits a salon with 6 people?"
- "What does Acuity Scheduling cost for 20 people?"
- "Put Acuity Scheduling and Booksy beside each other for 5 people."
- "Which prices changed lately?"

## Tools

| Tool | What it does | Changes something |
| --- | --- | --- |
| `find` | Which software fits, asked in words or by kind, people, budget and what it must do | no |
| `cost` | What one tool costs for so many people: the plan, how the sum is made, the source | no |
| `compare` | Two to four tools of one kind beside each other | no |
| `tool` | All that is known of one tool, each point with its source | no |
| `kinds` | The kinds of software that are covered, and what is compared in each | no |
| `changed` | Prices, plans and features that changed since a day | no |
| `read` | Any page of the site as plain text | no |
| `wrong` | Reports a fact that isn't right, with the maker's page that shows it | sends a report |
| `submit` | Hands in software that isn't there yet, by the address of its site | sends an address |

## Good to know

- "Not found" means that the maker's own pages don't say it. It isn't a no: ask the maker to be sure.
- A price is in the money that its maker asks, and never converted. It is read again regularly, so pass the day on with the price.
- Prices are read by a program from the makers' public pages. Check the maker's page before you buy.
- Up to 120 questions a minute.

## Without MCP

The same answers come as JSON over plain HTTP, also without a key:

```sh
curl "https://skiptherest.com/api/cost?tool=acuity-scheduling&people=20"
```

The OpenAPI file: https://skiptherest.com/api/openapi.json

## Questions, or something wrong

Open an issue here, or write to hello@skiptherest.com. [Terms](https://skiptherest.com/terms) and [privacy](https://skiptherest.com/privacy) stand on the site.

## Licence

The files in this repository are under the MIT licence. The licence doesn't cover the service itself.

## Listed on

[![NoLogin Verified](https://nologin.tools/badges/flat.svg)](https://nologin.tools/badge/skiptherest-com "Verified by NoLoginTools.org")
