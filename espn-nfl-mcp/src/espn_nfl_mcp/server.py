"""Main MCP server for ESPN NFL data."""

import json
from mcp.server import Server
from mcp.types import Tool, TextContent

from espn_nfl_mcp.rate_limiter import RateLimiter
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.api.scoreboard import ScoreboardAPI
from espn_nfl_mcp.api.summary import SummaryAPI
from espn_nfl_mcp.api.standings import StandingsAPI
from espn_nfl_mcp.api.team import TeamAPI
from espn_nfl_mcp.api.roster import RosterAPI
from espn_nfl_mcp.api.schedule import ScheduleAPI
from espn_nfl_mcp.api.boxscore import BoxscoreAPI
from espn_nfl_mcp.api.odds import OddsAPI
from espn_nfl_mcp.api.weather import WeatherAPI
from espn_nfl_mcp.api.news import NewsAPI
from espn_nfl_mcp.api.play_by_play import PlayByPlayAPI
from espn_nfl_mcp.api.injuries import InjuriesAPI
from espn_nfl_mcp.api.highlights import HighlightsAPI
from espn_nfl_mcp.api.player_stats import PlayerStatsAPI
from espn_nfl_mcp.api.team_stats import TeamStatsAPI
from espn_nfl_mcp.api.depth_chart import DepthChartAPI
from espn_nfl_mcp.api.transactions import TransactionsAPI
from espn_nfl_mcp.api.player_search import PlayerSearchAPI
from espn_nfl_mcp.api.draft import DraftAPI
from espn_nfl_mcp.api.venue import VenueAPI
from espn_nfl_mcp.api.matchup_history import MatchupHistoryAPI
from espn_nfl_mcp.api.game_summary import GameSummaryAPI
from espn_nfl_mcp.api.win_probabilities import WinProbabilitiesAPI
from espn_nfl_mcp.api.predictor import PredictorAPI
from espn_nfl_mcp.api.ats_record import ATSRecordAPI
from espn_nfl_mcp.api.odds_history import OddsHistoryAPI
from espn_nfl_mcp.api.futures import FuturesAPI
from espn_nfl_mcp.api.odds_records import OddsRecordsAPI
from espn_nfl_mcp.api.power_index import PowerIndexAPI
from espn_nfl_mcp.api.head_to_head_odds import HeadToHeadOddsAPI
from espn_nfl_mcp.api.team_odds_performance import TeamOddsPerformanceAPI
# The Odds API imports (optional - requires API key)
try:
    from espn_nfl_mcp.api.the_odds_api import TheOddsAPIClient, TheOddsAPIError
    from espn_nfl_mcp.tools.the_odds_api import TheOddsAPITools
    THE_ODDS_API_AVAILABLE = True
except (ImportError, ValueError) as e:
    # API key not set or import failed
    THE_ODDS_API_AVAILABLE = False
    TheOddsAPIClient = None
    TheOddsAPITools = None
from espn_nfl_mcp.tools.scoreboard import ScoreboardTool
from espn_nfl_mcp.tools.summary import SummaryTool
from espn_nfl_mcp.tools.standings import StandingsTool
from espn_nfl_mcp.tools.team import TeamTool
from espn_nfl_mcp.tools.roster import RosterTool
from espn_nfl_mcp.tools.schedule import ScheduleTool
from espn_nfl_mcp.tools.boxscore import BoxscoreTool
from espn_nfl_mcp.tools.odds import OddsTool
from espn_nfl_mcp.tools.weather import WeatherTool
from espn_nfl_mcp.tools.news import NewsTool
from espn_nfl_mcp.tools.play_by_play import PlayByPlayTool
from espn_nfl_mcp.tools.injuries import InjuriesTool
from espn_nfl_mcp.tools.highlights import HighlightsTool
from espn_nfl_mcp.tools.player_stats import PlayerStatsTool
from espn_nfl_mcp.tools.team_stats import TeamStatsTool
from espn_nfl_mcp.tools.depth_chart import DepthChartTool
from espn_nfl_mcp.tools.transactions import TransactionsTool
from espn_nfl_mcp.tools.player_search import PlayerSearchTool
from espn_nfl_mcp.tools.draft import DraftTool
from espn_nfl_mcp.tools.venue import VenueTool
from espn_nfl_mcp.tools.matchup_history import MatchupHistoryTool
from espn_nfl_mcp.tools.game_summary import GameSummaryTool
from espn_nfl_mcp.tools.win_probabilities import WinProbabilitiesTool
from espn_nfl_mcp.tools.predictor import PredictorTool
from espn_nfl_mcp.tools.ats_record import ATSRecordTool
from espn_nfl_mcp.tools.odds_history import OddsHistoryTool
from espn_nfl_mcp.tools.futures import FuturesTool
from espn_nfl_mcp.tools.odds_records import OddsRecordsTool
from espn_nfl_mcp.tools.power_index import PowerIndexTool
from espn_nfl_mcp.tools.head_to_head_odds import HeadToHeadOddsTool
from espn_nfl_mcp.tools.team_odds_performance import TeamOddsPerformanceTool

# Initialize core components
rate_limiter = RateLimiter(requests_per_second=1.0)
cache_manager = CacheManager(max_size=500)
api_client = ESPNAPIClient(rate_limiter=rate_limiter)

# Initialize API clients
scoreboard_api = ScoreboardAPI(api_client)
summary_api = SummaryAPI(api_client)
standings_api = StandingsAPI(api_client)
team_api = TeamAPI(api_client)
roster_api = RosterAPI(api_client)
schedule_api = ScheduleAPI(api_client)
boxscore_api = BoxscoreAPI(api_client)
odds_api = OddsAPI(api_client)
weather_api = WeatherAPI(api_client)
news_api = NewsAPI(api_client)
play_by_play_api = PlayByPlayAPI(api_client)
injuries_api = InjuriesAPI(api_client)
highlights_api = HighlightsAPI(api_client)
player_stats_api = PlayerStatsAPI(api_client)
team_stats_api = TeamStatsAPI(api_client)
depth_chart_api = DepthChartAPI(api_client)
transactions_api = TransactionsAPI(api_client)
player_search_api = PlayerSearchAPI(api_client)
draft_api = DraftAPI(api_client)
venue_api = VenueAPI(api_client)
matchup_history_api = MatchupHistoryAPI(api_client)
game_summary_api = GameSummaryAPI(api_client)
win_probabilities_api = WinProbabilitiesAPI(api_client)
predictor_api = PredictorAPI(api_client)
ats_record_api = ATSRecordAPI(api_client)
odds_history_api = OddsHistoryAPI(api_client)
futures_api = FuturesAPI(api_client)
odds_records_api = OddsRecordsAPI(api_client)
power_index_api = PowerIndexAPI(api_client)
head_to_head_odds_api = HeadToHeadOddsAPI(api_client)
team_odds_performance_api = TeamOddsPerformanceAPI(api_client)

# Initialize The Odds API client and tools (optional - requires API key)
the_odds_api_tools = None
if THE_ODDS_API_AVAILABLE and TheOddsAPIClient is not None:
    try:
        the_odds_api_client = TheOddsAPIClient(
            api_key=None,  # Will use THE_ODDS_API_KEY env var
            rate_limiter=rate_limiter,
            cache_manager=cache_manager,
        )
        the_odds_api_tools = TheOddsAPITools(the_odds_api_client)
    except (ValueError, Exception) as e:
        # API key not set or initialization failed
        THE_ODDS_API_AVAILABLE = False
        the_odds_api_tools = None

# Initialize tools
scoreboard_tool = ScoreboardTool(scoreboard_api, cache_manager)
summary_tool = SummaryTool(summary_api, cache_manager)
standings_tool = StandingsTool(standings_api, cache_manager)
team_tool = TeamTool(team_api, cache_manager)
roster_tool = RosterTool(roster_api, cache_manager)
schedule_tool = ScheduleTool(schedule_api, cache_manager)
boxscore_tool = BoxscoreTool(boxscore_api, cache_manager)
odds_tool = OddsTool(odds_api, cache_manager)
weather_tool = WeatherTool(weather_api, cache_manager)
news_tool = NewsTool(news_api, cache_manager)
play_by_play_tool = PlayByPlayTool(play_by_play_api, cache_manager)
injuries_tool = InjuriesTool(injuries_api, cache_manager)
highlights_tool = HighlightsTool(highlights_api, cache_manager)
player_stats_tool = PlayerStatsTool(player_stats_api, cache_manager)
team_stats_tool = TeamStatsTool(team_stats_api, cache_manager)
depth_chart_tool = DepthChartTool(depth_chart_api, cache_manager)
transactions_tool = TransactionsTool(transactions_api, cache_manager)
player_search_tool = PlayerSearchTool(player_search_api, cache_manager)
draft_tool = DraftTool(draft_api, cache_manager)
venue_tool = VenueTool(venue_api, cache_manager)
matchup_history_tool = MatchupHistoryTool(matchup_history_api, cache_manager)
game_summary_tool = GameSummaryTool(game_summary_api, cache_manager)
win_probabilities_tool = WinProbabilitiesTool(win_probabilities_api, cache_manager)
predictor_tool = PredictorTool(predictor_api, cache_manager)
ats_record_tool = ATSRecordTool(ats_record_api, cache_manager)
odds_history_tool = OddsHistoryTool(odds_history_api, cache_manager)
futures_tool = FuturesTool(futures_api, cache_manager)
odds_records_tool = OddsRecordsTool(odds_records_api, cache_manager)
power_index_tool = PowerIndexTool(power_index_api, cache_manager)
head_to_head_odds_tool = HeadToHeadOddsTool(head_to_head_odds_api, cache_manager)
team_odds_performance_tool = TeamOddsPerformanceTool(team_odds_performance_api, cache_manager)

# Initialize MCP server
app = Server("espn-nfl-mcp")

# Tool handlers dictionary
tool_handlers = {
    "espn_scoreboard": scoreboard_tool.handle,
    "espn_summary": summary_tool.handle,
    "espn_standings": standings_tool.handle,
    "espn_team": team_tool.handle,
    "espn_roster": roster_tool.handle,
    "espn_schedule": schedule_tool.handle,
    "espn_boxscore": boxscore_tool.handle,
    "espn_event_odds": odds_tool.handle,
    "espn_weather": weather_tool.handle,
    "espn_news": news_tool.handle,
    "espn_play_by_play": play_by_play_tool.handle,
    "espn_injuries": injuries_tool.handle,
    "espn_highlights": highlights_tool.handle,
    "espn_player_stats": player_stats_tool.handle,
    "espn_team_stats": team_stats_tool.handle,
    "espn_depth_chart": depth_chart_tool.handle,
    "espn_transactions": transactions_tool.handle,
    "espn_player_search": player_search_tool.handle,
    "espn_draft": draft_tool.handle,
    "espn_venue": venue_tool.handle,
    "espn_matchup_history": matchup_history_tool.handle,
    "espn_game_summary": game_summary_tool.handle,
    "espn_win_probabilities": win_probabilities_tool.handle,
    "espn_predictor": predictor_tool.handle,
    "espn_ats_record": ats_record_tool.handle,
    "espn_odds_history": odds_history_tool.handle,
    "espn_futures": futures_tool.handle,
    "espn_odds_records": odds_records_tool.handle,
    "espn_power_index": power_index_tool.handle,
    "espn_head_to_head_odds": head_to_head_odds_tool.handle,
    "espn_team_odds_performance": team_odds_performance_tool.handle,
}

# Add The Odds API tools if available
if THE_ODDS_API_AVAILABLE and the_odds_api_tools:
    tool_handlers["odds_list_sports"] = the_odds_api_tools.handle_list_sports
    tool_handlers["odds_get_nfl_odds"] = the_odds_api_tools.handle_get_nfl_odds
    tool_handlers["odds_get_event_odds"] = the_odds_api_tools.handle_get_event_odds
    tool_handlers["odds_get_historical_odds"] = the_odds_api_tools.handle_get_historical_odds
    tool_handlers["odds_compare_sportsbooks"] = the_odds_api_tools.handle_compare_sportsbooks
    tool_handlers["odds_get_best_lines"] = the_odds_api_tools.handle_get_best_lines


@app.list_tools()
async def list_tools() -> list[Tool]:
    """
    List all available MCP tools.
    
    Returns:
        List of Tool definitions
    """
    tools = [
        scoreboard_tool.get_tool_definition(),
        summary_tool.get_tool_definition(),
        standings_tool.get_tool_definition(),
        team_tool.get_tool_definition(),
        roster_tool.get_tool_definition(),
        schedule_tool.get_tool_definition(),
        boxscore_tool.get_tool_definition(),
        odds_tool.get_tool_definition(),
        weather_tool.get_tool_definition(),
        news_tool.get_tool_definition(),
        play_by_play_tool.get_tool_definition(),
        injuries_tool.get_tool_definition(),
        highlights_tool.get_tool_definition(),
        player_stats_tool.get_tool_definition(),
        team_stats_tool.get_tool_definition(),
        depth_chart_tool.get_tool_definition(),
        transactions_tool.get_tool_definition(),
        player_search_tool.get_tool_definition(),
        draft_tool.get_tool_definition(),
        venue_tool.get_tool_definition(),
        matchup_history_tool.get_tool_definition(),
        game_summary_tool.get_tool_definition(),
        win_probabilities_tool.get_tool_definition(),
        predictor_tool.get_tool_definition(),
        ats_record_tool.get_tool_definition(),
        odds_history_tool.get_tool_definition(),
        futures_tool.get_tool_definition(),
        odds_records_tool.get_tool_definition(),
        power_index_tool.get_tool_definition(),
        head_to_head_odds_tool.get_tool_definition(),
        team_odds_performance_tool.get_tool_definition(),
    ]
    
    # Add The Odds API tools if available
    if THE_ODDS_API_AVAILABLE and the_odds_api_tools:
        odds_tool_definitions = the_odds_api_tools.get_tool_definitions()
        tools.extend(odds_tool_definitions)
    
    return tools


@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    """
    Route tool calls to appropriate handlers.
    
    Args:
        name: Tool name
        arguments: Tool arguments
    
    Returns:
        Tool response content
    """
    if name not in tool_handlers:
        error_msg = json.dumps({"error": f"Unknown tool: {name}"}, indent=2)
        return [TextContent(type="text", text=error_msg)]
    
    handler = tool_handlers[name]
    return await handler(arguments)


async def main():
    """Main entry point for running the MCP server via stdio."""
    from mcp.server.stdio import stdio_server
    
    async with stdio_server() as (read_stream, write_stream):
        await app.run(read_stream, write_stream, app.create_initialization_options())


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())

