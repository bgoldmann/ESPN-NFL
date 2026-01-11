# The Odds API Implementation

**Date:** January 2025  
**Status:** ✅ **IMPLEMENTED**

---

## 📋 Overview

Successfully integrated **The Odds API** (the-odds-api.com) into the ESPN NFL MCP Server, adding 6 new tools for accessing betting odds from multiple sportsbooks.

---

## 🔧 Implementation Details

### Files Created

1. **`src/espn_nfl_mcp/api/the_odds_api.py`**
   - `TheOddsAPIClient` - Main API client with authentication, rate limiting, and caching
   - Methods: `list_sports()`, `get_odds()`, `get_event_odds()`, `get_historical_odds()`

2. **`src/espn_nfl_mcp/schemas/the_odds_api.py`**
   - Pydantic models for API responses
   - Models: `OddsEvent`, `OddsBookmaker`, `OddsMarket`, `OddsOutcome`, etc.

3. **`src/espn_nfl_mcp/tools/the_odds_api.py`**
   - `TheOddsAPITools` - MCP tool handlers
   - 6 tool handlers for all endpoints

### Server Integration

- **Optional Integration:** Tools only load if `THE_ODDS_API_KEY` environment variable is set
- **Graceful Fallback:** Server continues to work without The Odds API
- **Automatic Registration:** Tools are automatically added to `list_tools()` and `call_tool()`

---

## 🛠️ Tools Implemented

### 1. **odds_list_sports**
Get list of available sports from The Odds API.

**Parameters:** None

**Returns:** List of sports with keys, titles, and metadata

---

### 2. **odds_get_nfl_odds**
Get current NFL betting odds from multiple sportsbooks (DraftKings, FanDuel, BetMGM, etc.).

**Parameters:**
- `regions` (optional): Comma-separated regions (us, uk, au, eu). Default: `us`
- `markets` (optional): Comma-separated markets (h2h, spreads, totals). Default: `h2h,spreads,totals`
- `odds_format` (optional): `american` or `decimal`. Default: `american`

**Returns:** Array of games with odds from multiple sportsbooks

---

### 3. **odds_get_event_odds**
Get betting odds for a specific NFL game/event from all sportsbooks.

**Parameters:**
- `event_id` (required): Event ID from odds response
- `regions` (optional): Comma-separated regions. Default: `us`
- `markets` (optional): Comma-separated markets. Default: `h2h,spreads,totals`
- `odds_format` (optional): `american` or `decimal`. Default: `american`

**Returns:** Detailed odds for specific game from all sportsbooks

---

### 4. **odds_get_historical_odds**
Get historical betting odds for completed NFL games (for CLV analysis).

**Parameters:**
- `event_ids` (optional): Comma-separated event IDs
- `commence_time_from` (optional): ISO 8601 timestamp for start date
- `commence_time_to` (optional): ISO 8601 timestamp for end date
- `regions` (optional): Comma-separated regions. Default: `us`
- `markets` (optional): Comma-separated markets. Default: `h2h,spreads,totals`

**Returns:** Historical odds data for analysis

---

### 5. **odds_compare_sportsbooks**
Compare betting odds across all sportsbooks for a specific NFL game.

**Parameters:**
- `event_id` (required): Event ID from odds response
- `market` (optional): Market type (h2h, spreads, totals). Default: `h2h`

**Returns:** Comparison of odds from all sportsbooks

---

### 6. **odds_get_best_lines**
Find the best betting odds (highest value) across all sportsbooks for a specific NFL game.

**Parameters:**
- `event_id` (required): Event ID from odds response
- `market` (optional): Market type (h2h, spreads, totals). Default: `h2h`

**Returns:** Best odds for each outcome across all sportsbooks

---

## ⚙️ Configuration

### API Key Setup

1. **Get API Key:** Register at https://the-odds-api.com/
2. **Set Environment Variable:**
   ```bash
   export THE_ODDS_API_KEY="your_api_key_here"
   ```

3. **Or in `.env` file:**
   ```
   THE_ODDS_API_KEY=your_api_key_here
   ```

### Caching Strategy

- **Live Odds:** 5 minutes TTL (odds update frequently)
- **Historical Odds:** 1 hour TTL (static data)
- **Sports List:** 1 hour TTL (rarely changes)

### Rate Limiting

- Uses shared `RateLimiter` (1 request/second)
- Respects The Odds API rate limits
- Free tier: 500 requests/month

---

## 🔗 Integration with ESPN Tools

### Complementary Data

- **ESPN Tools:** Game data, scores, stats, weather, injuries
- **The Odds API Tools:** Betting odds from multiple sportsbooks

### Use Cases

1. **Line Shopping:** Compare odds across sportsbooks to find best value
2. **CLV Analysis:** Use historical odds to analyze closing line value
3. **Odds Movement:** Track how odds change over time
4. **Best Lines:** Automatically find the best odds for each outcome
5. **Multi-Source Analysis:** Combine ESPN game data with betting odds

---

## 📊 Example Usage

### Get Current NFL Odds
```python
# Tool: odds_get_nfl_odds
# Parameters: {"regions": "us", "markets": "h2h,spreads,totals"}
# Returns: List of games with odds from DraftKings, FanDuel, BetMGM, etc.
```

### Compare Sportsbooks
```python
# Tool: odds_compare_sportsbooks
# Parameters: {"event_id": "abc123", "market": "h2h"}
# Returns: Comparison showing which sportsbook has best odds for each team
```

### Find Best Lines
```python
# Tool: odds_get_best_lines
# Parameters: {"event_id": "abc123", "market": "spreads"}
# Returns: Best spread odds across all sportsbooks
```

---

## ⚠️ Error Handling

### API Errors

- **401 Unauthorized:** Invalid API key
- **403 Forbidden:** Rate limit exceeded or account issue
- **429 Too Many Requests:** Rate limit hit
- **500 Server Error:** API issue (retry with backoff)

### Graceful Degradation

- If API key not set: Tools are not registered (server still works)
- If API call fails: Returns error message in JSON format
- If rate limit hit: Returns error with suggestion to wait

---

## ✅ Testing

### Prerequisites

1. **API Key:** Must have valid The Odds API key
2. **Environment:** Set `THE_ODDS_API_KEY` environment variable
3. **Dependencies:** All dependencies installed

### Test Commands

```bash
# Test API client import
python3 -c "from espn_nfl_mcp.api.the_odds_api import TheOddsAPIClient"

# Test tools import
python3 -c "from espn_nfl_mcp.tools.the_odds_api import TheOddsAPITools"

# Test server integration
python3 -m espn_nfl_mcp.server
```

---

## 📝 Next Steps

1. **Get API Key:** Register at https://the-odds-api.com/
2. **Test Tools:** Verify all 6 tools work with real API key
3. **Update Documentation:** Add examples to README
4. **Add Tests:** Create unit tests for API client and tools

---

## 🎯 Status

**Implementation:** ✅ **COMPLETE**

- ✅ API client implemented
- ✅ Pydantic schemas created
- ✅ 6 MCP tools implemented
- ✅ Server integration complete
- ✅ Error handling implemented
- ✅ Caching implemented
- ✅ Rate limiting implemented

**Ready for:** Testing with real API key

---

**Note:** The Odds API requires a paid subscription for production use. Free tier (500 requests/month) is available for testing.

