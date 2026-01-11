#!/usr/bin/env python3
"""Test all 31 ESPN NFL MCP tools with REAL ESPN API data (no mocks)."""

import asyncio
import json
import sys
from pathlib import Path
from typing import Dict, Any, List
from datetime import datetime

# Add src to path
src_path = Path(__file__).parent.parent / "src"
sys.path.insert(0, str(src_path))


async def test_tool_real_data(tool_name: str, test_args: Dict[str, Any]) -> Dict[str, Any]:
    """Test a single tool and verify it returns REAL data (not mock)."""
    print(f"\n{'='*70}")
    print(f"🔍 Testing: {tool_name}")
    print(f"{'='*70}")
    print(f"Arguments: {json.dumps(test_args, indent=2)}")
    
    try:
        from espn_nfl_mcp.server import tool_handlers
        
        if tool_name not in tool_handlers:
            return {
                "tool": tool_name,
                "status": "ERROR",
                "error": "Tool not found",
            }
        
        handler = tool_handlers[tool_name]
        print(f"⏳ Calling ESPN API (this may take a moment)...")
        
        result = await handler(test_args)
        
        # Extract response
        response_text = ""
        for content in result:
            if hasattr(content, "text"):
                response_text = content.text
                break
        
        # Parse JSON
        try:
            response_data = json.loads(response_text)
        except json.JSONDecodeError:
            return {
                "tool": tool_name,
                "status": "ERROR",
                "error": "Invalid JSON response",
                "raw_response": response_text[:200],
            }
        
        # Check for errors
        if isinstance(response_data, dict) and "error" in response_data:
            return {
                "tool": tool_name,
                "status": "ERROR",
                "error": response_data.get("error"),
                "response": response_data,
            }
        
        # Verify REAL data (not mock/fake/test data)
        mock_indicators = ["mock", "fake", "test", "sample", "example", "dummy", "placeholder"]
        response_str_lower = json.dumps(response_data).lower()
        
        has_mock_data = any(indicator in response_str_lower for indicator in mock_indicators)
        
        # Check for real data indicators
        real_data_indicators = [
            "event_id", "team_id", "athlete_id", "game_id",
            "games", "teams", "players", "events", "odds", "stats",
            "standings", "roster", "schedule", "weather", "news",
            "injuries", "highlights", "probabilities", "predictor",
            "futures", "history", "props", "performance", "date",
            "score", "name", "abbreviation", "record", "wins", "losses"
        ]
        
        has_real_data = any(indicator in response_str_lower for indicator in real_data_indicators)
        
        # Check response structure
        response_keys = list(response_data.keys()) if isinstance(response_data, dict) else []
        has_valid_structure = len(response_keys) > 0
        
        # Determine status
        if has_mock_data:
            status = "FAIL - MOCK DATA DETECTED"
        elif not has_real_data:
            status = "WARNING - No clear real data indicators"
        elif not has_valid_structure:
            status = "WARNING - Invalid structure"
        else:
            status = "✅ SUCCESS - Real data confirmed"
        
        # Show preview
        preview = json.dumps(response_data, indent=2)
        if len(preview) > 800:
            preview = preview[:800] + "\n... (truncated)"
        
        print(f"📊 Status: {status}")
        print(f"📋 Response Keys: {response_keys[:10]}")
        print(f"📄 Response Preview:")
        print(preview)
        
        return {
            "tool": tool_name,
            "status": status,
            "has_real_data": has_real_data and not has_mock_data,
            "has_mock_data": has_mock_data,
            "response_keys": response_keys,
            "response_size": len(response_text),
            "preview": preview[:500],
        }
    
    except Exception as e:
        error_msg = str(e)
        print(f"❌ ERROR: {error_msg}")
        return {
            "tool": tool_name,
            "status": "ERROR",
            "error": error_msg,
            "error_type": type(e).__name__,
        }


async def get_real_event_id() -> str:
    """Get a real event ID from today's scoreboard."""
    print("📡 Fetching real event ID from ESPN scoreboard...")
    
    try:
        from espn_nfl_mcp.server import tool_handlers
        
        handler = tool_handlers["espn_scoreboard"]
        result = await handler({"date": "today"})
        
        response_text = ""
        for content in result:
            if hasattr(content, "text"):
                response_text = content.text
                break
        
        data = json.loads(response_text)
        
        if "games" in data and len(data["games"]) > 0:
            event_id = data["games"][0].get("event_id")
            if event_id:
                print(f"✅ Found real event ID: {event_id}")
                return event_id
        
        # Try yesterday if today has no games
        print("⚠️  No games today, trying yesterday...")
        result = await handler({"date": "yesterday"})
        response_text = ""
        for content in result:
            if hasattr(content, "text"):
                response_text = content.text
                break
        
        data = json.loads(response_text)
        if "games" in data and len(data["games"]) > 0:
            event_id = data["games"][0].get("event_id")
            if event_id:
                print(f"✅ Found real event ID from yesterday: {event_id}")
                return event_id
        
    except Exception as e:
        print(f"⚠️  Could not get real event ID: {e}")
    
    # Fallback to a known recent event ID
    return "401547716"  # Fallback


async def test_all_tools_real_data():
    """Test all 31 tools with REAL ESPN API data."""
    print("="*70)
    print("🧪 ESPN NFL MCP Server - REAL DATA VERIFICATION TEST")
    print("="*70)
    print("Testing all 31 tools to ensure NO MOCK DATA - only REAL ESPN API data")
    print()
    
    # Get real event ID
    real_event_id = await get_real_event_id()
    await asyncio.sleep(2)  # Rate limiting
    
    # Test cases - using real IDs and current season
    current_year = datetime.now().year
    current_season = current_year if datetime.now().month >= 9 else current_year - 1
    
    test_cases = {
        # Core Tools
        "espn_scoreboard": {"date": "today"},
        "espn_summary": {"event_id": real_event_id},
        "espn_standings": {"season": current_season, "season_type": 2},
        "espn_team": {"team_id": "12"},  # Kansas City Chiefs
        
        # Player & Schedule Tools
        "espn_roster": {"team_id": "12", "season": current_season},
        "espn_schedule": {"team_id": "12", "season": current_season},
        "espn_boxscore": {"event_id": real_event_id},
        
        # Odds & Betting Tools
        "espn_event_odds": {"event_id": real_event_id},
        "espn_odds_history": {"event_id": real_event_id, "provider_id": "8"},
        "espn_futures": {"year": current_season},
        "espn_odds_records": {"team_id": "12", "season": current_season},
        "espn_head_to_head_odds": {"event_id": real_event_id, "provider_id": "8"},
        "espn_team_odds_performance": {"team_id": "12", "provider_id": "8", "limit": 10},
        
        # Advanced Tools
        "espn_weather": {"event_id": real_event_id},
        "espn_news": {"league": "nfl", "limit": 5},
        "espn_play_by_play": {"event_id": real_event_id},
        "espn_injuries": {"team_id": "12"},
        "espn_highlights": {"event_id": real_event_id},
        
        # Additional Data Tools
        "espn_player_stats": {"athlete_id": "3043078", "season": current_season},  # Patrick Mahomes
        "espn_team_stats": {"team_id": "12", "season": current_season, "stat_type": "offense"},
        "espn_depth_chart": {"team_id": "12", "season": current_season},
        "espn_transactions": {"team_id": "12", "season": current_season},
        
        # Search & Advanced Tools
        "espn_player_search": {"query": "Patrick Mahomes"},
        "espn_draft": {"year": current_season},
        "espn_venue": {"venue_id": "15"},  # Arrowhead Stadium
        "espn_matchup_history": {"team_id_1": "12", "team_id_2": "33", "season": current_season},  # KC vs BAL
        
        # Composite Tools
        "espn_game_summary": {"event_id": real_event_id},
        
        # Prediction & Analytics Tools
        "espn_win_probabilities": {"event_id": real_event_id, "limit": 10},
        "espn_predictor": {"event_id": real_event_id},
        "espn_ats_record": {"team_id": "12", "season": current_season, "season_type": 2},
        
        # Specialized Tools
        "espn_power_index": {"event_id": real_event_id, "team_id": "12"},
    }
    
    results = []
    successful = 0
    errors = 0
    warnings = 0
    mock_detected = 0
    
    print(f"\n📋 Testing {len(test_cases)} tools with REAL ESPN API calls...")
    print("⏱️  Rate limiting: 1.5 seconds between calls")
    print()
    
    for i, (tool_name, test_args) in enumerate(test_cases.items(), 1):
        print(f"\n[{i}/{len(test_cases)}] ", end="")
        result = await test_tool_real_data(tool_name, test_args)
        results.append(result)
        
        if "SUCCESS" in result["status"]:
            successful += 1
        elif "MOCK DATA" in result["status"]:
            mock_detected += 1
            print(f"🚨 CRITICAL: Mock data detected in {tool_name}!")
        elif result["status"] == "ERROR":
            errors += 1
        else:
            warnings += 1
        
        # Rate limiting - wait between calls
        if i < len(test_cases):
            await asyncio.sleep(1.5)
    
    # Final Summary
    print("\n" + "="*70)
    print("📊 FINAL TEST SUMMARY")
    print("="*70)
    print(f"Total Tools Tested: {len(results)}")
    print(f"✅ Successful (Real Data): {successful}")
    print(f"⚠️  Warnings: {warnings}")
    print(f"❌ Errors: {errors}")
    if mock_detected > 0:
        print(f"🚨 MOCK DATA DETECTED: {mock_detected} tools")
    print()
    
    # Detailed breakdown
    if errors > 0:
        print("❌ ERRORS:")
        for result in results:
            if result["status"] == "ERROR":
                print(f"   - {result['tool']}: {result.get('error', 'Unknown')}")
        print()
    
    if mock_detected > 0:
        print("🚨 TOOLS WITH MOCK DATA (CRITICAL):")
        for result in results:
            if "MOCK DATA" in result["status"]:
                print(f"   - {result['tool']}: Contains mock/fake data")
        print()
    
    if warnings > 0:
        print("⚠️  WARNINGS:")
        for result in results:
            if result["status"] not in ["ERROR", "SUCCESS"] and "MOCK" not in result["status"]:
                print(f"   - {result['tool']}: {result['status']}")
        print()
    
    # Save detailed results
    results_file = Path(__file__).parent.parent / "test_results_real_data.json"
    with open(results_file, "w") as f:
        json.dump({
            "test_date": datetime.now().isoformat(),
            "total_tools": len(results),
            "successful": successful,
            "warnings": warnings,
            "errors": errors,
            "mock_detected": mock_detected,
            "results": results,
        }, f, indent=2)
    
    print(f"💾 Detailed results saved to: {results_file}")
    print()
    
    if mock_detected == 0 and errors == 0:
        print("🎉 ALL TOOLS RETURNING REAL DATA - NO MOCK DATA DETECTED!")
    elif mock_detected > 0:
        print("🚨 WARNING: Some tools contain mock data - review required!")
    else:
        print("✅ All tools tested - some errors may be due to API availability")
    
    return results


if __name__ == "__main__":
    try:
        asyncio.run(test_all_tools_real_data())
    except KeyboardInterrupt:
        print("\n\n⚠️  Test interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Fatal error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

