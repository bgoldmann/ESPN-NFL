#!/usr/bin/env python3
"""Test all 31 ESPN NFL MCP tools with real API calls."""

import asyncio
import json
import sys
from pathlib import Path
from typing import Dict, Any, List

# Add src to path
src_path = Path(__file__).parent.parent / "src"
sys.path.insert(0, str(src_path))

from espn_nfl_mcp.server import tool_handlers, list_tools


async def test_tool(tool_name: str, test_args: Dict[str, Any]) -> Dict[str, Any]:
    """Test a single tool with given arguments."""
    print(f"\n{'='*60}")
    print(f"Testing: {tool_name}")
    print(f"{'='*60}")
    
    if tool_name not in tool_handlers:
        return {
            "tool": tool_name,
            "status": "ERROR",
            "error": f"Tool not found in tool_handlers",
        }
    
    try:
        handler = tool_handlers[tool_name]
        result = await handler(test_args)
        
        # Extract text content
        response_text = ""
        for content in result:
            if hasattr(content, "text"):
                response_text = content.text
                break
        
        # Parse JSON response
        try:
            response_data = json.loads(response_text)
        except json.JSONDecodeError:
            response_data = {"raw": response_text[:200]}  # First 200 chars
        
        # Check for real data indicators
        has_real_data = False
        error_indicators = ["mock", "fake", "test", "sample", "example", "dummy"]
        
        if isinstance(response_data, dict):
            # Check for error
            if "error" in response_data:
                return {
                    "tool": tool_name,
                    "status": "ERROR",
                    "error": response_data.get("error"),
                    "response": response_data,
                }
            
            # Check for real data
            response_str = json.dumps(response_data).lower()
            has_error_keywords = any(keyword in response_str for keyword in error_indicators)
            
            # Check for actual data fields
            has_data_fields = any(key in response_data for key in [
                "games", "teams", "players", "events", "odds", "stats",
                "standings", "roster", "schedule", "weather", "news",
                "injuries", "highlights", "probabilities", "predictor",
                "futures", "history", "props", "performance"
            ])
            
            has_real_data = has_data_fields and not has_error_keywords
        
        return {
            "tool": tool_name,
            "status": "SUCCESS" if has_real_data else "WARNING",
            "has_real_data": has_real_data,
            "response_keys": list(response_data.keys()) if isinstance(response_data, dict) else [],
            "response_preview": json.dumps(response_data, indent=2)[:500] if isinstance(response_data, dict) else str(response_data)[:500],
        }
    
    except Exception as e:
        return {
            "tool": tool_name,
            "status": "ERROR",
            "error": str(e),
            "error_type": type(e).__name__,
        }


async def test_all_tools():
    """Test all 31 tools with real API calls."""
    print("="*60)
    print("ESPN NFL MCP Server - Complete Tool Testing")
    print("="*60)
    print(f"Testing all 31 tools with REAL ESPN API data...")
    print()
    
    # Get current date for testing
    from datetime import datetime
    today = datetime.now().strftime("%Y%m%d")
    
    # Test cases for each tool
    test_cases = {
        # Core Tools
        "espn_scoreboard": {"date": "today"},
        "espn_summary": {"event_id": "401547716"},  # Need a real event ID
        "espn_standings": {"season": 2024, "season_type": 2},
        "espn_team": {"team_id": "12"},  # Kansas City Chiefs
        
        # Player & Schedule Tools
        "espn_roster": {"team_id": "12", "season": 2024},
        "espn_schedule": {"team_id": "12", "season": 2024},
        "espn_boxscore": {"event_id": "401547716"},
        
        # Odds & Betting Tools
        "espn_event_odds": {"event_id": "401547716"},
        "espn_odds_history": {"event_id": "401547716", "provider_id": "8"},
        "espn_futures": {"year": 2024},
        "espn_odds_records": {"team_id": "12", "season": 2024},
        "espn_head_to_head_odds": {"event_id": "401547716", "provider_id": "8"},
        "espn_team_odds_performance": {"team_id": "12", "provider_id": "8"},
        
        # Advanced Tools
        "espn_weather": {"event_id": "401547716"},
        "espn_news": {"league": "nfl", "limit": 5},
        "espn_play_by_play": {"event_id": "401547716"},
        "espn_injuries": {"team_id": "12"},
        "espn_highlights": {"event_id": "401547716"},
        
        # Additional Data Tools
        "espn_player_stats": {"athlete_id": "3043078", "season": 2024},  # Patrick Mahomes
        "espn_team_stats": {"team_id": "12", "season": 2024, "stat_type": "offense"},
        "espn_depth_chart": {"team_id": "12", "season": 2024},
        "espn_transactions": {"team_id": "12", "season": 2024},
        
        # Search & Advanced Tools
        "espn_player_search": {"query": "Patrick Mahomes"},
        "espn_draft": {"year": 2024},
        "espn_venue": {"venue_id": "15"},  # Arrowhead Stadium
        "espn_matchup_history": {"team_id_1": "12", "team_id_2": "33", "season": 2024},  # KC vs BAL
        
        # Composite Tools
        "espn_game_summary": {"event_id": "401547716"},
        
        # Prediction & Analytics Tools
        "espn_win_probabilities": {"event_id": "401547716", "limit": 10},
        "espn_predictor": {"event_id": "401547716"},
        "espn_ats_record": {"team_id": "12", "season": 2024, "season_type": 2},
        
        # Specialized Tools
        "espn_power_index": {"event_id": "401547716", "team_id": "12"},
    }
    
    results = []
    successful = 0
    errors = 0
    warnings = 0
    
    # First, get a real event ID from scoreboard
    print("Step 1: Getting real event ID from scoreboard...")
    try:
        scoreboard_handler = tool_handlers["espn_scoreboard"]
        scoreboard_result = await scoreboard_handler({"date": "today"})
        
        scoreboard_text = ""
        for content in scoreboard_result:
            if hasattr(content, "text"):
                scoreboard_text = content.text
                break
        
        scoreboard_data = json.loads(scoreboard_text)
        
        # Extract real event ID from scoreboard
        real_event_id = None
        if "games" in scoreboard_data and len(scoreboard_data["games"]) > 0:
            real_event_id = scoreboard_data["games"][0].get("event_id")
            print(f"✅ Found real event ID: {real_event_id}")
            
            # Update test cases with real event ID
            for tool_name in test_cases:
                if "event_id" in test_cases[tool_name]:
                    test_cases[tool_name]["event_id"] = real_event_id
        else:
            print("⚠️  No games found in scoreboard, using default event ID")
    
    except Exception as e:
        print(f"⚠️  Could not get real event ID: {e}")
        print("Using default test event IDs...")
    
    # Test each tool
    print(f"\nStep 2: Testing all {len(test_cases)} tools...")
    print()
    
    for tool_name, test_args in test_cases.items():
        result = await test_tool(tool_name, test_args)
        results.append(result)
        
        if result["status"] == "SUCCESS":
            successful += 1
            print(f"✅ {tool_name}: SUCCESS - Real data returned")
        elif result["status"] == "WARNING":
            warnings += 1
            print(f"⚠️  {tool_name}: WARNING - Check response")
        else:
            errors += 1
            print(f"❌ {tool_name}: ERROR - {result.get('error', 'Unknown error')}")
        
        # Small delay to respect rate limiting
        await asyncio.sleep(1.5)
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    print(f"Total Tools Tested: {len(results)}")
    print(f"✅ Successful: {successful}")
    print(f"⚠️  Warnings: {warnings}")
    print(f"❌ Errors: {errors}")
    print()
    
    # Detailed results
    if errors > 0:
        print("ERRORS:")
        for result in results:
            if result["status"] == "ERROR":
                print(f"  - {result['tool']}: {result.get('error', 'Unknown')}")
        print()
    
    if warnings > 0:
        print("WARNINGS:")
        for result in results:
            if result["status"] == "WARNING":
                print(f"  - {result['tool']}: Check response data")
        print()
    
    # Save results to file
    results_file = Path(__file__).parent.parent / "test_results.json"
    with open(results_file, "w") as f:
        json.dump(results, f, indent=2)
    
    print(f"✅ Detailed results saved to: {results_file}")
    
    return results


if __name__ == "__main__":
    asyncio.run(test_all_tools())

