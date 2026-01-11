# 🚀 Run ESPN NFL MCP Server

## ✅ Installation Complete

The server has been installed locally in a virtual environment.

---

## 🎯 Quick Start

### Option 1: Run Server Directly

```bash
cd "/Users/berniegoldmann/Desktop/Project/ESPN NFL/espn-nfl-mcp"

# Activate virtual environment
source venv/bin/activate

# Run server
python3 -m espn_nfl_mcp.server
```

### Option 2: Use Script

```bash
cd "/Users/berniegoldmann/Desktop/Project/ESPN NFL/espn-nfl-mcp"

# Activate virtual environment
source venv/bin/activate

# Run using dev server script
python3 scripts/dev_server.py
```

---

## 🔧 Running in Different Modes

### MCP Protocol (stdio) - For Claude Desktop

The server runs in stdio mode by default, which is compatible with MCP clients:

```bash
source venv/bin/activate
python3 -m espn_nfl_mcp.server
```

Then configure Claude Desktop or your MCP client to use this command.

### HTTP Server Mode (Optional)

To run as HTTP server with REST API:

```bash
source venv/bin/activate
python3 scripts/http_server.py 8000
```

Then access:
- Health: http://localhost:8000/health
- Tools: http://localhost:8000/tools
- Docs: http://localhost:8000/docs
- Call tool: POST http://localhost:8000/tools/call

---

## 🧪 Test the Server

### Quick Test

```bash
source venv/bin/activate
python3 scripts/test_tools_simple.py
```

### Full Test (All 31 Tools)

```bash
source venv/bin/activate
python3 scripts/test_tools_real_data.py
```

---

## 📋 Available Tools

The server provides **31 tools** for NFL data:

1. `espn_scoreboard` - Today's games
2. `espn_summary` - Game summary
3. `espn_standings` - Team standings
4. `espn_team` - Team information
5. `espn_roster` - Team roster
6. `espn_schedule` - Team schedule
7. `espn_boxscore` - Game boxscore
8. `espn_event_odds` - Betting odds
9. `espn_odds_history` - Odds history
10. `espn_futures` - Futures betting
11. `espn_odds_records` - Odds records
12. `espn_head_to_head_odds` - Head-to-head odds
13. `espn_team_odds_performance` - Team odds performance
14. `espn_weather` - Game weather
15. `espn_news` - NFL news
16. `espn_play_by_play` - Play-by-play data
17. `espn_injuries` - Injury reports
18. `espn_highlights` - Game highlights
19. `espn_player_stats` - Player statistics
20. `espn_team_stats` - Team statistics
21. `espn_depth_chart` - Depth chart
22. `espn_transactions` - Transactions
23. `espn_player_search` - Player search
24. `espn_draft` - Draft information
25. `espn_venue` - Venue information
26. `espn_matchup_history` - Matchup history
27. `espn_game_summary` - Composite game summary
28. `espn_win_probabilities` - Win probabilities
29. `espn_predictor` - Game predictor
30. `espn_ats_record` - Against the spread record
31. `espn_power_index` - Power index ratings

---

## 🔌 Connect with MCP Client

### Claude Desktop Configuration

Add to `~/.config/claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "espn-nfl-mcp": {
      "command": "python3",
      "args": [
        "-m",
        "espn_nfl_mcp.server"
      ],
      "cwd": "/Users/berniegoldmann/Desktop/Project/ESPN NFL/espn-nfl-mcp"
    }
  }
}
```

**Note:** Make sure to activate the virtual environment first, or use the full path to the venv python.

### Alternative: Use venv Python

```json
{
  "mcpServers": {
    "espn-nfl-mcp": {
      "command": "/Users/berniegoldmann/Desktop/Project/ESPN NFL/espn-nfl-mcp/venv/bin/python3",
      "args": [
        "-m",
        "espn_nfl_mcp.server"
      ],
      "cwd": "/Users/berniegoldmann/Desktop/Project/ESPN NFL/espn-nfl-mcp"
    }
  }
}
```

---

## 🐳 Docker Option (If Available)

If Docker Desktop is running:

```bash
# Build and start
docker-compose build
docker-compose up -d

# Run tests
docker-compose exec espn-nfl-mcp python3 scripts/test_tools_simple.py

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

---

## 📊 Verify Installation

```bash
source venv/bin/activate

# Check tools are loaded
python3 -c "import sys; sys.path.insert(0, 'src'); from espn_nfl_mcp.server import tool_handlers; print(f'{len(tool_handlers)} tools loaded')"

# Should output: "31 tools loaded"
```

---

## ✅ Server Status

- ✅ **Installed:** Virtual environment created
- ✅ **Dependencies:** All packages installed
- ✅ **Tools:** 31 tools available
- ✅ **Ready:** Server ready to run

---

## 🎯 Next Steps

1. **Run server:** `source venv/bin/activate && python3 -m espn_nfl_mcp.server`
2. **Test tools:** `source venv/bin/activate && python3 scripts/test_tools_simple.py`
3. **Connect client:** Configure Claude Desktop or MCP client
4. **Start using:** All 31 tools available for NFL data!

---

**Status:** ✅ **INSTALLED AND READY TO RUN**

