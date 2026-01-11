# 🧪 Testing Guide - Real Data Verification

**Purpose:** Test all 31 tools to ensure they return REAL ESPN API data (no mocks)

---

## 🚀 Quick Start

### Option 1: Docker (Recommended)

```bash
# 1. Start Docker Desktop

# 2. Build and start
docker-compose build
docker-compose up -d

# 3. Run comprehensive test
docker-compose exec espn-nfl-mcp python3 scripts/test_tools_real_data.py

# Or use the test script
chmod +x scripts/test_all_tools_docker.sh
./scripts/test_all_tools_docker.sh
```

### Option 2: Local Installation

```bash
# 1. Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -e .

# 3. Run test
python3 scripts/test_tools_real_data.py
```

---

## 📋 Test Scripts

### 1. Quick Test (`test_tools_simple.py`)
Tests 3 key tools quickly:
- `espn_scoreboard`
- `espn_standings`
- `espn_team`

```bash
python3 scripts/test_tools_simple.py
```

### 2. Comprehensive Test (`test_tools_real_data.py`)
Tests all 31 tools with real data verification:
- Verifies NO mock/fake/test data
- Checks for real data indicators
- Tests with real event IDs from ESPN
- Rate limiting respected (1.5s between calls)

```bash
python3 scripts/test_tools_real_data.py
```

### 3. Docker Test Script (`test_all_tools_docker.sh`)
Automated Docker testing:
- Builds image
- Starts container
- Runs comprehensive test
- Shows results

```bash
chmod +x scripts/test_all_tools_docker.sh
./scripts/test_all_tools_docker.sh
```

---

## ✅ What Gets Tested

### Real Data Verification

Each tool is tested for:
- ✅ **Real API responses** (not mocked)
- ✅ **Valid data structure** (expected fields present)
- ✅ **No mock indicators** (no "mock", "fake", "test", "sample" keywords)
- ✅ **Real data indicators** (event_id, team_id, actual scores, etc.)

### Test Coverage

All 31 tools tested:
1. Core Tools (4): scoreboard, summary, standings, team
2. Player & Schedule (3): roster, schedule, boxscore
3. Odds & Betting (6): event_odds, odds_history, futures, odds_records, head_to_head_odds, team_odds_performance
4. Advanced Tools (5): weather, news, play_by_play, injuries, highlights
5. Additional Data (4): player_stats, team_stats, depth_chart, transactions
6. Search & Advanced (4): player_search, draft, venue, matchup_history
7. Composite (1): game_summary
8. Prediction & Analytics (3): win_probabilities, predictor, ats_record
9. Specialized (1): power_index

---

## 📊 Expected Results

### Success Criteria

✅ **All tools return real data:**
- No mock/fake/test data detected
- Valid JSON responses
- Expected data fields present
- Real ESPN API data confirmed

### Common Issues

⚠️ **API Unavailable:**
- Some endpoints may return errors during off-season
- Event IDs may not exist for past games
- This is expected and not a code issue

⚠️ **Rate Limiting:**
- Tests include 1.5s delays between calls
- If you see rate limit errors, increase delay

❌ **Mock Data Detected:**
- If any tool shows mock data, it's a critical issue
- Review the tool's API client implementation

---

## 🔍 Manual Testing

### Test Individual Tool

```python
import asyncio
import sys
from pathlib import Path

sys.path.insert(0, 'src')
from espn_nfl_mcp.server import tool_handlers

async def test_tool():
    handler = tool_handlers["espn_scoreboard"]
    result = await handler({"date": "today"})
    
    for content in result:
        if hasattr(content, "text"):
            print(content.text)
            break

asyncio.run(test_tool())
```

### Test in Docker

```bash
# Start container
docker-compose up -d

# Test specific tool
docker-compose exec espn-nfl-mcp python3 -c "
import asyncio
import sys
sys.path.insert(0, 'src')
from espn_nfl_mcp.server import tool_handlers

async def test():
    result = await tool_handlers['espn_scoreboard']({'date': 'today'})
    for c in result:
        if hasattr(c, 'text'):
            print(c.text)
            break

asyncio.run(test())
"
```

---

## 📝 Test Results

Results are saved to:
- `test_results_real_data.json` - Complete test results
- Console output - Real-time test progress

### Result Format

```json
{
  "test_date": "2025-01-22T...",
  "total_tools": 31,
  "successful": 28,
  "warnings": 2,
  "errors": 1,
  "mock_detected": 0,
  "results": [
    {
      "tool": "espn_scoreboard",
      "status": "✅ SUCCESS - Real data confirmed",
      "has_real_data": true,
      "has_mock_data": false,
      "response_keys": ["date", "games", "count"],
      "response_size": 15234
    }
  ]
}
```

---

## 🚨 Troubleshooting

### Docker Not Running

```bash
# Check Docker status
docker info

# Start Docker Desktop manually
# Then retry
docker-compose up -d
```

### Import Errors

```bash
# In Docker
docker-compose exec espn-nfl-mcp pip list | grep mcp

# Locally
pip list | grep mcp
```

### Rate Limiting

If you see rate limit errors:
- Increase delay in test script (currently 1.5s)
- Test fewer tools at once
- Use different ESPN API endpoints

### No Games Available

During off-season:
- Some tools may return empty results
- This is expected behavior
- Tests will show warnings, not errors

---

## ✅ Verification Checklist

After running tests, verify:

- [ ] All 31 tools tested
- [ ] No mock data detected
- [ ] Real event IDs used
- [ ] Real team IDs used
- [ ] Real player IDs used
- [ ] Responses contain actual ESPN data
- [ ] No "mock", "fake", "test" keywords in responses
- [ ] Valid JSON structure
- [ ] Expected fields present

---

**For issues, check:**
- Docker logs: `docker-compose logs espn-nfl-mcp`
- Test results: `test_results_real_data.json`
- Server status: `docker-compose ps`

