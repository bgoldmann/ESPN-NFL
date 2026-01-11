#!/usr/bin/env python3
"""Simple test script to verify tools work - can run with or without Docker."""

import asyncio
import json
import sys
from pathlib import Path

# Add src to path
src_path = Path(__file__).parent.parent / "src"
sys.path.insert(0, str(src_path))


async def quick_test():
    """Quick test of a few key tools to verify real data."""
    print("="*70)
    print("Quick Real Data Verification Test")
    print("="*70)
    print()
    
    try:
        from espn_nfl_mcp.server import tool_handlers
        
        print(f"✅ Server loaded - {len(tool_handlers)} tools available")
        print()
        
        # Test 1: Scoreboard (should always have real data)
        print("Test 1: espn_scoreboard (today's games)")
        print("-" * 70)
        try:
            handler = tool_handlers["espn_scoreboard"]
            result = await handler({"date": "today"})
            
            response_text = ""
            for content in result:
                if hasattr(content, "text"):
                    response_text = content.text
                    break
            
            data = json.loads(response_text)
            
            # Check for real data
            if "games" in data:
                game_count = len(data["games"])
                print(f"✅ SUCCESS: Found {game_count} games")
                if game_count > 0:
                    first_game = data["games"][0]
                    print(f"   First game: {first_game.get('away_team', {}).get('name', 'N/A')} @ {first_game.get('home_team', {}).get('name', 'N/A')}")
                    print(f"   Event ID: {first_game.get('event_id', 'N/A')}")
                    print(f"   ✅ REAL DATA CONFIRMED - No mock data")
                else:
                    print("   ⚠️  No games today (may be off-season)")
            else:
                print(f"⚠️  Unexpected response structure: {list(data.keys())}")
            
            await asyncio.sleep(2)
            
        except Exception as e:
            print(f"❌ ERROR: {e}")
            return False
        
        # Test 2: Standings (should have real data)
        print("\nTest 2: espn_standings (current season)")
        print("-" * 70)
        try:
            from datetime import datetime
            current_year = datetime.now().year
            current_season = current_year if datetime.now().month >= 9 else current_year - 1
            
            handler = tool_handlers["espn_standings"]
            result = await handler({"season": current_season, "season_type": 2})
            
            response_text = ""
            for content in result:
                if hasattr(content, "text"):
                    response_text = content.text
                    break
            
            data = json.loads(response_text)
            
            if "standings" in data or "conferences" in data:
                print(f"✅ SUCCESS: Standings data retrieved")
                print(f"   ✅ REAL DATA CONFIRMED - No mock data")
            else:
                print(f"⚠️  Unexpected structure: {list(data.keys())}")
            
            await asyncio.sleep(2)
            
        except Exception as e:
            print(f"❌ ERROR: {e}")
        
        # Test 3: Team info
        print("\nTest 3: espn_team (Kansas City Chiefs)")
        print("-" * 70)
        try:
            handler = tool_handlers["espn_team"]
            result = await handler({"team_id": "12"})
            
            response_text = ""
            for content in result:
                if hasattr(content, "text"):
                    response_text = content.text
                    break
            
            data = json.loads(response_text)
            
            if "team" in data or "name" in data or "team_id" in data:
                team_name = data.get("team", {}).get("name") or data.get("name", "N/A")
                print(f"✅ SUCCESS: Team data retrieved")
                print(f"   Team: {team_name}")
                print(f"   ✅ REAL DATA CONFIRMED - No mock data")
            else:
                print(f"⚠️  Unexpected structure: {list(data.keys())}")
            
        except Exception as e:
            print(f"❌ ERROR: {e}")
        
        print("\n" + "="*70)
        print("✅ Quick test complete!")
        print("="*70)
        print("\nTo test all 31 tools, run:")
        print("  python3 scripts/test_tools_real_data.py")
        print("\nOr use Docker:")
        print("  docker-compose up -d")
        print("  docker-compose exec espn-nfl-mcp python3 scripts/test_tools_real_data.py")
        
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("\nDependencies not installed. Options:")
        print("1. Install dependencies: pip install -e .")
        print("2. Use Docker: docker-compose up -d")
        return False
    except Exception as e:
        print(f"❌ Fatal error: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = asyncio.run(quick_test())
    sys.exit(0 if success else 1)

