# Install Skip The Rest

This is a remote MCP server. There is nothing to clone, build or start, and it needs no key.

1. Open the MCP settings of the client.
2. Add this server:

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

3. Check it: the server lists five tools, among them `find_software`, `get_software_cost` and `compare_software`. Call `list_software_kinds` without arguments to see what is covered.
