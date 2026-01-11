# 🧪 How to Run Tests - Step by Step

## Prerequisites

1. **Docker Desktop** must be running
   - Check: `docker info` should work
   - If not: Start Docker Desktop application

2. **OR** Python 3.10+ with dependencies installed

---

## 🐳 Method 1: Docker (Easiest)

### Step 1: Start Docker Desktop
- Open Docker Desktop application
- Wait until it shows "Docker is running"

### Step 2: Build and Start

```bash
cd "/Users/berniegoldmann/Desktop/Project/ESPN NFL/espn-nfl-mcp"

# Build Docker image
docker-compose build

# Start container
docker-compose up -d

# Verify it's running
docker-compose ps
```

### Step 3: Run Tests

```bash
# Quick test (3 tools)
docker-compose exec espn-nfl-mcp python3 scripts/test_tools_simple.py

# Full test (all 31 tools) - takes ~5-10 minutes
docker-compose exec espn-nfl-mcp python3 scripts/test_tools_real_data.py
```

### Step 4: View Results

```bash
# View logs
docker-compose logs -f espn-nfl-mcp

# Check test results file
cat test_results_real_data.json
```

---

## 💻 Method 2: Local (Without Docker)

### Step 1: Create Virtual Environment

```bash
cd "/Users/berniegoldmann/Desktop/Project/ESPN NFL/espn-nfl-mcp"

python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 2: Install Dependencies

```bash
pip install -e .
```

### Step 3: Run Tests

```bash
# Quick test
python3 scripts/test_tools_simple.py

# Full test
python3 scripts/test_tools_real_data.py
```

---

## 📊 What to Expect

### Successful Test Output

```
✅ SUCCESS - Real data confirmed
📋 Response Keys: ['date', 'games', 'count']
📄 Response Preview:
{
  "date": "20250122",
  "games": [
    {
      "event_id": "401547716",
      "away_team": {
        "name": "Kansas City Chiefs",
        "score": 24
      },
      ...
    }
  ]
}
```

### Error Output

```
❌ ERROR: Tool not found
   or
❌ ERROR: Invalid event_id format
```

### Mock Data Detection

```
🚨 CRITICAL: Mock data detected in espn_scoreboard!
   Status: FAIL - MOCK DATA DETECTED
```

---

## ✅ Success Criteria

After running tests, you should see:

- ✅ All 31 tools tested
- ✅ 28-31 tools successful (some may fail during off-season)
- ✅ 0 tools with mock data
- ✅ Real ESPN API data in all responses
- ✅ Valid JSON structure
- ✅ Real event IDs, team IDs, player IDs

---

## 🔧 Troubleshooting

### "Docker daemon not running"
- Start Docker Desktop
- Wait for it to fully start
- Run `docker info` to verify

### "ModuleNotFoundError: No module named 'mcp'"
- Install dependencies: `pip install -e .`
- Or use Docker method

### "No games found"
- May be off-season
- Try different date: `{"date": "20241215"}` (during season)

### Rate limiting errors
- Tests include delays (1.5s between calls)
- If still getting errors, increase delay in test script

---

## 📝 Next Steps After Testing

1. **Review Results:**
   ```bash
   cat test_results_real_data.json | python3 -m json.tool
   ```

2. **Check for Mock Data:**
   - Search for "mock", "fake", "test" in results
   - Should find 0 occurrences

3. **Verify Real Data:**
   - Check event IDs are real (9-digit numbers)
   - Check team names are actual NFL teams
   - Check scores are real numbers

4. **If All Pass:**
   - ✅ Server is ready for production
   - ✅ All tools returning real ESPN data
   - ✅ No mock data detected

---

**Ready to test? Run:**

```bash
# Docker method (recommended)
docker-compose build && docker-compose up -d
docker-compose exec espn-nfl-mcp python3 scripts/test_tools_real_data.py
```

