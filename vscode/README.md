# Skip The Rest

What an online tool costs for your number of people, and which one fits, without leaving the editor. Each price comes with the maker's own page and the day it was last seen there. No account and no key.

## Use

Open the command palette and choose one:

- **Skip The Rest: What does a tool cost for your team?** Type the name or the site of a tool and how many you are. You get the plan you need, the sum for all of you, how that sum is made, and what it would be with fewer or more people.
- **Skip The Rest: Which tool fits your team?** Say what you need, in your own words, with a budget if you have one.

It knows the kinds of tools that small teams use, such as booking, invoicing, help desk, newsletter and signing tools. When a tool is missing, it says so.

## For the agent in your editor

In VS Code the extension also offers the server of [Skip The Rest](https://skiptherest.com) to the agent, so that it can look up a price with its page instead of guessing. Start it under **MCP: List Servers**. For other editors the address is `https://skiptherest.com/mcp`; the steps for each stand [here](https://github.com/LaunchYay/skip-the-rest-mcp#add-it).

## Good to know

- A price is in the money that its maker asks. It isn't converted.
- When something wasn't found on the maker's site, that isn't a no. Ask the maker to be sure.
- What is sent to skiptherest.com: the words you type and the number of people, only when you ask. Nothing from your files. [Privacy](https://skiptherest.com/privacy)

Both commands take arguments, for a keybinding of your own:

```json
{ "key": "ctrl+alt+c", "command": "skipTheRest.cost", "args": "calendly.com" }
```

The API behind it: https://skiptherest.com/api. MIT licence.
