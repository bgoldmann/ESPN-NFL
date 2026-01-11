# The Odds API Setup

**Date:** January 2025  
**Status:** ✅ **CONFIGURED**

---

## ✅ Configuration Complete

The `THE_ODDS_API_KEY` has been added and configured. The Odds API tools are now available.

---

## 📋 Setup Verification

### ✅ API Key Configuration
- ✅ `.env` file exists
- ✅ `THE_ODDS_API_KEY` found in `.env`
- ✅ Server code checks for API key on startup
- ✅ Tools conditionally registered when API key is available

### ✅ Available Tools

When `THE_ODDS_API_KEY` is set, **6 additional tools** are available:

1. **`odds_list_sports`** - List all sports available from The Odds API
2. **`odds_get_nfl_odds`** - Get current NFL odds from multiple sportsbooks
3. **`odds_get_event_odds`** - Get odds for a specific NFL event/game
4. **`odds_get_historical_odds`** - Get historical NFL odds for past events
5. **`odds_compare_sportsbooks`** - Compare NFL odds across different sportsbooks
6. **`odds_get_best_lines`** - Find the best available NFL betting lines

---

## 🔧 How It Works

### Initialization Flow

1. **Server Startup:**
   ```python
   # Try to import The Odds API modules
   try:
       from espn_nfl_mcp.api.the_odds_api import TheOddsAPIClient
       from espn_nfl_mcp.tools.the_odds_api import TheOddsAPITools
       THE_ODDS_API_AVAILABLE = True
   except (ImportError, ValueError):
       THE_ODDS_API_AVAILABLE = False
   ```

2. **Client Initialization:**
   ```python
   if THE_ODDS_API_AVAILABLE and TheOddsAPIClient is not None:
       try:
           the_odds_api_client = TheOddsAPIClient(
               api_key=None,  # Uses THE_ODDS_API_KEY env var
               rate_limiter=rate_limiter,
               cache_manager=cache_manager,
           )
           the_odds_api_tools = TheOddsAPITools(the_odds_api_client)
       except (ValueError, Exception):
           # API key not set or initialization failed
           THE_ODDS_API_AVAILABLE = False
   ```

3. **Tool Registration:**
   ```python
   # Add to tool_handlers
   if THE_ODDS_API_AVAILABLE and the_odds_api_tools:
       tool_handlers["odds_list_sports"] = the_odds_api_tools.handle_list_sports
       tool_handlers["odds_get_nfl_odds"] = the_odds_api_tools.handle_get_nfl_odds
       # ... (all 6 tools) ...
   
   # Add to list_tools()
   if THE_ODDS_API_AVAILABLE and the_odds_api_tools:
       odds_tool_definitions = the_odds_api_tools.get_tool_definitions()
       tools.extend(odds_tool_definitions)
   ```

---

## 📊 Total Tools Available

With `THE_ODDS_API_KEY` configured:

- ✅ **31 ESPN Tools** - Always available
- ✅ **6 The Odds API Tools** - Available when API key is set
- ✅ **Total: 37 Tools**

---

## 🔑 API Key Location

The API key is loaded from:

1. **Environment Variable:** `THE_ODDS_API_KEY`
2. **`.env` File:** `THE_ODDS_API_KEY=your_key_here`

The client checks for the API key in this order:
1. Parameter passed to `TheOddsAPIClient(api_key=...)`
2. `THE_ODDS_API_KEY` environment variable
3. Raises `ValueError` if not found

---

## ✅ Verification

### Check API Key is Set

```bash
# Check .env file
grep THE_ODDS_API_KEY .env

# Or check environment
echo $THE_ODDS_API_KEY
```

### Test Tool Availability

When the server starts, check `list_tools()` output:
- Should include 6 `odds_*` tools if API key is set
- Should only include 31 ESPN tools if API key is not set

---

## 🚀 Usage

### Example: Get NFL Odds

```python
# Get current NFL odds from multiple sportsbooks
result = await call_tool("odds_get_nfl_odds", {
    "regions": "us",
    "markets": "h2h,spreads,totals"
})
```

### Example: Compare Sportsbooks

```python
# Compare odds across different sportsbooks
result = await call_tool("odds_compare_sportsbooks", {
    "event_id": "nfl_event_id",
    "market": "h2h"
})
```

### Example: Get Best Lines

```python
# Find the best available betting lines
result = await call_tool("odds_get_best_lines", {
    "event_id": "nfl_event_id",
    "markets": "h2h,spreads,totals"
})
```

---

## 📝 Notes

1. **Free Tier:** The Odds API free tier includes 500 requests/month
2. **Rate Limiting:** The client respects rate limits automatically
3. **Caching:** Responses are cached for 5 minutes by default
4. **Error Handling:** Tools gracefully handle API errors and rate limits

---

## ✅ Status

**The Odds API is configured and ready to use!**

- ✅ API key configured
- ✅ Client initialization working
- ✅ 6 tools registered and available
- ✅ Total: 37 tools (31 ESPN + 6 The Odds API)

---

**Last Updated:** January 2025

