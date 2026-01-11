# Setup Documentation

Setup and installation guides for the ESPN NFL MCP Server.

## Contents

- **CLAUDE_DESKTOP_SETUP.md** - Complete guide for setting up Claude Desktop integration
- **RUN_SERVER.md** - Instructions for running the server in different modes

## Quick Start

1. **Install the server:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -e .
   ```

2. **Set up Claude Desktop:**
   - See `CLAUDE_DESKTOP_SETUP.md` for detailed instructions
   - Copy `../configuration/claude_desktop_config.json` to `~/Library/Application Support/Claude/claude_desktop_config.json`

3. **Run the server:**
   - See `RUN_SERVER.md` for different run modes

