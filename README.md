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

There is also an extension with two commands, *What does a tool cost for your team?* and *Which tool fits your team?*. It stands in [Open VSX](https://open-vsx.org/extension/skiptherest/skip-the-rest), the store of the editors made from VS Code; its code is in [vscode](vscode).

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

## Tools

All five only read. None of them buys, cancels or changes anything.

| Tool | What it does |
| --- | --- |
| `find_software` | Up to three tools that fit a need, a number of people and a budget, with what each lacks |
| `get_software_cost` | What one named tool costs for so many people: the plan, how the sum is made, the source |
| `compare_software` | Two to four named tools of one kind beside each other |
| `get_software_details` | Who one tool is for, who should not take it, its limits and its plans, each with its source |
| `list_software_kinds` | The kinds of software that are covered, and what is compared in each |

## Without the service

[`prices-2026-12`](prices-2026-12) holds a dated copy of the prices: what 184 tools cost a team of 1, 5, 10, 25 and 50 people, read in December 2026, each with the maker's page and the day it was seen there. A small script answers from that file with no network at all:

```sh
python3 prices-2026-12/cost.py Calendly 10
```

The file isn't updated. The prices of today stand at https://skiptherest.com/guides/free-plans.

## What leaves your computer

The plugin files here (`plugin.json`, `mcp.json` and the skill) are settings and text. They run no code of their own, keep no data and need no key. When an assistant uses a tool, its question goes to https://skiptherest.com over HTTPS: the words, the names of tools, the number of people and the budget. Nothing else from your computer is sent. Leave names and other private details out of the question. What Skip The Rest keeps stands on its [privacy page](https://skiptherest.com/privacy).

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

## For Dify

The folder [`dify`](dify) has the source of a small plugin with three tools for apps built in Dify: find software, what it costs for so many people, and two to four tools beside each other. It asks the same API.

## Questions, or something wrong

Open an issue here, or write to hello@skiptherest.com. [Terms](https://skiptherest.com/terms) and [privacy](https://skiptherest.com/privacy) stand on the site.

## Licence

The files in this repository are under the MIT licence. The licence doesn't cover the service itself.

## Listed on

[Claude Code Marketplace](https://www.claudemarketplace.net/mcp/skip-the-rest), [OpenClaw Directory](https://openclawdir.com/plugins/skip-the-rest-5i0nzn)

[![Featured on LaunchIndex](https://launchindex.io/badge/skip-the-rest.svg)](https://launchindex.io/tool/skip-the-rest)
