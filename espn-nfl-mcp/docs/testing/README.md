# Testing Documentation

Testing guides and test results for the ESPN NFL MCP Server.

## Contents

- **TESTING_GUIDE.md** - Comprehensive testing guide with all test procedures
- **RUN_TESTS.md** - Quick reference for running tests
- **TESTING_READY.md** - Testing setup status and checklist
- **START_TESTING.md** - Quick start guide for testing
- **TESTING_RESULTS_SUMMARY.md** - Summary of test results

## Quick Test

```bash
# Quick test (3 tools)
source venv/bin/activate
python3 scripts/test_tools_simple.py

# Full test (all 31 tools)
python3 scripts/test_tools_real_data.py

# Docker test
docker-compose up -d
docker-compose exec espn-nfl-mcp python3 scripts/test_tools_real_data.py
```

## Test Scripts

- `scripts/test_tools_simple.py` - Quick test (3 tools, ~30 seconds)
- `scripts/test_tools_real_data.py` - Full test (all 31 tools, ~5-10 minutes)
- `scripts/test_all_tools.py` - Alternative test script
- `scripts/test_all_tools_docker.sh` - Docker test script

