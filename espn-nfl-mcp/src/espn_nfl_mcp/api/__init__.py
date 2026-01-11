"""ESPN API client modules."""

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

__all__ = [
    "ESPNAPIClient",
    "ScoreboardAPI",
    "SummaryAPI",
    "StandingsAPI",
    "TeamAPI",
    "RosterAPI",
    "ScheduleAPI",
    "BoxscoreAPI",
    "OddsAPI",
    "WeatherAPI",
    "NewsAPI",
    "PlayByPlayAPI",
    "InjuriesAPI",
    "HighlightsAPI",
    "PlayerStatsAPI",
    "TeamStatsAPI",
    "DepthChartAPI",
    "TransactionsAPI",
    "PlayerSearchAPI",
    "DraftAPI",
    "VenueAPI",
    "MatchupHistoryAPI",
    "GameSummaryAPI",
    "WinProbabilitiesAPI",
    "PredictorAPI",
    "ATSRecordAPI",
    "OddsHistoryAPI",
    "FuturesAPI",
    "OddsRecordsAPI",
    "PowerIndexAPI",
    "HeadToHeadOddsAPI",
    "TeamOddsPerformanceAPI",
]

