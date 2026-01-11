# Configuration Documentation

Configuration files and examples for the ESPN NFL MCP Server.

## Contents

- **claude_desktop_config.json** - Example Claude Desktop configuration

## Configuration Files

### Claude Desktop Configuration

The `claude_desktop_config.json` file provides an example configuration for Claude Desktop integration.

**Location:** `~/Library/Application Support/Claude/claude_desktop_config.json`

**Example:**
```json
{
  "mcpServers": {
    "espn-nfl-mcp": {
      "command": "/path/to/espn-nfl-mcp/venv/bin/python3",
      "args": ["-m", "espn_nfl_mcp.server"],
      "cwd": "/path/to/espn-nfl-mcp"
    }
  }
}
```

See [Setup/CLAUDE_DESKTOP_SETUP.md](../setup/CLAUDE_DESKTOP_SETUP.md) for detailed setup instructions.

