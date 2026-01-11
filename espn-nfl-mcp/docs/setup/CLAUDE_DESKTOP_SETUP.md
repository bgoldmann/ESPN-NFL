# 🔌 Claude Desktop Setup - ESPN NFL MCP Server

**Status:** ✅ **Configuration added to Claude Desktop**

---

## ✅ Configuration Complete

The ESPN NFL MCP server has been added to Claude Desktop configuration.

**Config File Location:**
```
~/Library/Application Support/Claude/claude_desktop_config.json
```

**Server Configuration:**
```json
{
  "mcpServers": {
    "espn-nfl-mcp": {
      "command": "/Users/berniegoldmann/Desktop/Project/ESPN NFL/espn-nfl-mcp/venv/bin/python3",
      "args": ["-m", "espn_nfl_mcp.server"],
      "cwd": "/Users/berniegoldmann/Desktop/Project/ESPN NFL/espn-nfl-mcp"
    }
  }
}
```

---

## 🔄 Next Steps

### Step 1: Restart Claude Desktop

1. **Quit Claude Desktop completely**
   - Press `Cmd + Q` or select "Quit Claude" from menu
   - Make sure it's fully closed (check Activity Monitor if needed)

2. **Reopen Claude Desktop**
   - Open Claude Desktop application
   - The MCP server will automatically start

### Step 2: Verify Server Connection

1. **Open Claude Desktop**
2. **Check Server Status:**
   - Look for "espn-nfl-mcp" in the MCP servers list
   - Status should show as "Connected" or "Ready"

3. **Test a Tool:**
   - Try asking: "What NFL games are happening today?"
   - Claude should use the `espn_scoreboard` tool
   - If working, you'll see real NFL data!

---

## ✅ Available Tools in Claude Desktop

Once connected, Claude can use all **31 tools**:

### Core Tools
- `espn_scoreboard` - Today's NFL games
- `espn_summary` - Game summaries
- `espn_standings` - Team standings
- `espn_team` - Team information

### Betting & Odds
- `espn_event_odds` - Betting odds for games
- `espn_odds_history` - Odds movement history
- `espn_futures` - Futures betting markets
- `espn_win_probabilities` - Win probabilities
- `espn_predictor` - Game predictions
- `espn_ats_record` - Against the spread records
- `espn_odds_records` - Team betting records
- `espn_head_to_head_odds` - Head-to-head odds
- `espn_team_odds_performance` - Team odds performance

### Advanced Data
- `espn_roster` - Team rosters
- `espn_schedule` - Team schedules
- `espn_boxscore` - Game boxscores
- `espn_weather` - Game weather conditions
- `espn_news` - NFL news
- `espn_play_by_play` - Play-by-play data
- `espn_injuries` - Injury reports
- `espn_highlights` - Game highlights

### Statistics & Analytics
- `espn_player_stats` - Player statistics
- `espn_team_stats` - Team statistics
- `espn_depth_chart` - Depth charts
- `espn_transactions` - Player transactions
- `espn_player_search` - Search for players
- `espn_matchup_history` - Team matchup history

### Specialized
- `espn_draft` - Draft information
- `espn_venue` - Venue information
- `espn_game_summary` - Composite game summary
- `espn_power_index` - Power index ratings

---

## 🧪 Test Commands

Once Claude Desktop is restarted, try these:

1. **"What NFL games are happening today?"**
   - Uses: `espn_scoreboard`

2. **"Show me the Kansas City Chiefs roster"**
   - Uses: `espn_roster`, `espn_team`

3. **"What are the betting odds for today's games?"**
   - Uses: `espn_event_odds`

4. **"Show me the current NFL standings"**
   - Uses: `espn_standings`

5. **"What's the latest NFL news?"**
   - Uses: `espn_news`

---

## 🔧 Troubleshooting

### Server Not Connecting

1. **Check Python Path:**
   ```bash
   /Users/berniegoldmann/Desktop/Project/ESPN NFL/espn-nfl-mcp/venv/bin/python3 --version
   ```
   Should show Python 3.13.5 or similar

2. **Verify Server Works:**
   ```bash
   cd "/Users/berniegoldmann/Desktop/Project/ESPN NFL/espn-nfl-mcp"
   source venv/bin/activate
   python3 -m espn_nfl_mcp.server
   ```
   Should start without errors

3. **Check Config File:**
   ```bash
   cat ~/Library/Application\ Support/Claude/claude_desktop_config.json | python3 -m json.tool
   ```
   Should show valid JSON with `espn-nfl-mcp` server

### Server Errors

1. **Check Claude Desktop Logs:**
   - Open Console app (Applications > Utilities > Console)
   - Filter for "Claude" or "mcp"
   - Look for error messages

2. **Test Server Manually:**
   ```bash
   cd "/Users/berniegoldmann/Desktop/Project/ESPN NFL/espn-nfl-mcp"
   source venv/bin/activate
   python3 scripts/test_tools_simple.py
   ```
   Should show successful tests

### Tools Not Available

1. **Restart Claude Desktop** (completely quit and reopen)
2. **Check Server Status** in Claude Desktop settings
3. **Verify Tools:**
   ```bash
   python3 -c "import sys; sys.path.insert(0, 'src'); from espn_nfl_mcp.server import tool_handlers; print(f'{len(tool_handlers)} tools available')"
   ```
   Should show: `31 tools available`

---

## 📝 Manual Configuration (If Needed)

If automatic configuration didn't work, manually edit:

```bash
# Open config file
open ~/Library/Application\ Support/Claude/claude_desktop_config.json
```

Or edit with:
```bash
nano ~/Library/Application\ Support/Claude/claude_desktop_config.json
```

Add/update the `mcpServers` section:
```json
{
  "mcpServers": {
    "espn-nfl-mcp": {
      "command": "/Users/berniegoldmann/Desktop/Project/ESPN NFL/espn-nfl-mcp/venv/bin/python3",
      "args": ["-m", "espn_nfl_mcp.server"],
      "cwd": "/Users/berniegoldmann/Desktop/Project/ESPN NFL/espn-nfl-mcp"
    }
  }
}
```

---

## ✅ Verification Checklist

- [ ] Config file created/updated
- [ ] Claude Desktop restarted
- [ ] Server shows as connected in Claude Desktop
- [ ] Can ask Claude about NFL games
- [ ] Tools are being used (check Claude's tool usage)
- [ ] Real data returned (not mock/test data)

---

## 🎉 Success!

Once Claude Desktop is restarted and connected:

✅ **31 tools available** for NFL data  
✅ **Real ESPN API data** (no mocks)  
✅ **All tools working** and tested  
✅ **Ready for advanced NFL betting analysis**  

Try asking Claude:
- "Analyze today's NFL games with betting odds"
- "Compare the Chiefs and Ravens using all available data"
- "Show me injury reports for today's games"
- "What are the win probabilities for this week's games?"

---

**Status:** ✅ **CONFIGURED AND READY**

**Next:** Restart Claude Desktop to activate the server!

