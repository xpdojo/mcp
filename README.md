# MCP

The Model Context Protocol (MCP) is an open standard and open-source framework introduced by Anthropic in November 2024 to standardize the way artificial intelligence (AI) systems like large language models (LLMs) integrate and share data with external tools, systems, and data sources.

# MCP Configs

command는 절대 경로로 지정.
JavaScript의 경우 node, npx 혹은 `which npx`의 절대 경로,
Python의 경우 python3, venv/bin/python 혹은 `which python3`의 절대 경로

JSON schema는 [MCP 표준](https://modelcontextprotocol.io/docs/develop/connect-local-servers)

```sh
# (macOS 기준)
# Antigravity - Google
$HOME/.gemini/antigravity/mcp_config.json

# Claude - Anthropic
"$HOME/Library/Application Support/Claude/claude_desktop_config.json"

# Cursor
$HOME/.cursor/mcp.json
```

```json
{
  "mcpServers": {
    "local-file-search": {
      // "command": "/path/venv/bin/python",
      "command": "/Library/Frameworks/Python.framework/Versions/3.13/bin/python3",
      "args": [
        "/path/mcp/python-local-file-search/server.py"
      ]
    }
  }
}
```
