"""ESPN game summary composite API client."""

from typing import Dict, Any, Optional
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.api.summary import SummaryAPI
from espn_nfl_mcp.api.scoreboard import ScoreboardAPI
from espn_nfl_mcp.api.odds import OddsAPI
from espn_nfl_mcp.api.weather import WeatherAPI
from espn_nfl_mcp.api.boxscore import BoxscoreAPI
from espn_nfl_mcp.utils import validate_event_id


class GameSummaryAPI:
    """ESPN game summary composite API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize game summary API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
        self.summary_api = SummaryAPI(api_client)
        self.scoreboard_api = ScoreboardAPI(api_client)
        self.odds_api = OddsAPI(api_client)
        self.weather_api = WeatherAPI(api_client)
        self.boxscore_api = BoxscoreAPI(api_client)
    
    async def get_game_summary(
        self, event_id: str, include_odds: bool = True, include_weather: bool = True
    ) -> Dict[str, Any]:
        """
        Get comprehensive game summary by aggregating data from multiple sources.
        
        Args:
            event_id: ESPN event ID
            include_odds: Whether to include betting odds (default: True)
            include_weather: Whether to include weather data (default: True)
        
        Returns:
            Comprehensive game summary dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If event_id format is invalid
        """
        # Validate event ID
        if not validate_event_id(event_id):
            raise ValueError(f"Invalid event_id format: {event_id}")
        
        # Get base summary (always needed)
        summary_response = await self.summary_api.get_summary(event_id)
        
        # Get additional data in parallel (if requested)
        additional_data = {}
        
        try:
            if include_odds:
                try:
                    odds_response = await self.odds_api.get_odds(event_id)
                    additional_data["odds"] = self.odds_api.extract_odds(
                        odds_response, event_id
                    )
                except Exception:
                    # Odds not available - continue without it
                    additional_data["odds"] = None
        except Exception:
            additional_data["odds"] = None
        
        try:
            if include_weather:
                weather_response = await self.weather_api.get_weather(event_id)
                additional_data["weather"] = self.weather_api.extract_weather(
                    weather_response, event_id
                )
        except Exception:
            additional_data["weather"] = None
        
        # Combine all data
        return {
            "summary": summary_response,
            "additional": additional_data,
        }
    
    def extract_game_summary(
        self,
        combined_response: Dict[str, Any],
        event_id: str,
    ) -> Dict[str, Any]:
        """
        Extract and combine game summary from multiple sources.
        
        Args:
            combined_response: Combined response from multiple API calls
            event_id: ESPN event ID
        
        Returns:
            Comprehensive game summary data dictionary
        """
        summary_response = combined_response.get("summary", {})
        additional_data = combined_response.get("additional", {})
        
        # Extract from summary
        header = summary_response.get("header", {})
        competitions = header.get("competitions", [{}])
        competition = competitions[0] if competitions else {}
        
        # Extract teams
        competitors = competition.get("competitors", [])
        home_team = None
        away_team = None
        home_score = None
        away_score = None
        
        for competitor in competitors:
            team = competitor.get("team", {})
            score = competitor.get("score")
            
            if competitor.get("homeAway") == "home":
                home_team = {
                    "team_id": team.get("id", ""),
                    "name": team.get("displayName", ""),
                    "abbreviation": team.get("abbreviation", ""),
                    "score": int(score) if score else None,
                }
                home_score = int(score) if score else None
            else:
                away_team = {
                    "team_id": team.get("id", ""),
                    "name": team.get("displayName", ""),
                    "abbreviation": team.get("abbreviation", ""),
                    "score": int(score) if score else None,
                }
                away_score = int(score) if score else None
        
        # Extract status
        status = competition.get("status", {})
        status_type = status.get("type", {})
        
        # Extract venue
        venue = competition.get("venue", {})
        venue_data = None
        if venue:
            venue_data = {
                "id": venue.get("id"),
                "full_name": venue.get("fullName", ""),
                "city": venue.get("address", {}).get("city"),
                "state": venue.get("address", {}).get("state"),
            }
        
        # Extract game info
        game_info = summary_response.get("gameInfo", {})
        attendance = competition.get("attendance")
        
        # Extract top performers
        top_performers = self.summary_api.extract_top_performers(summary_response)
        
        # Extract team stats
        team_stats = self.summary_api.extract_team_stats(summary_response)
        
        # Format final score
        final_score = None
        if home_score is not None and away_score is not None:
            final_score = f"{away_score}-{home_score}"  # Away-Home format
        
        # Build comprehensive summary
        game_summary = {
            "event_id": event_id,
            "date": competition.get("date", ""),
            "name": header.get("name", ""),
            "short_name": header.get("shortName", ""),
            "home_team": home_team,
            "away_team": away_team,
            "final_score": final_score,
            "status": {
                "type": status_type.get("name", "") if status_type else "",
                "detail": status_type.get("detail", "") if status_type else "",
                "clock": status.get("clock"),
                "period": status.get("period"),
            },
            "venue": venue_data,
            "attendance": attendance,
            "top_performers": top_performers,
            "team_stats": team_stats,
        }
        
        # Add optional data
        if additional_data.get("odds"):
            game_summary["odds"] = additional_data["odds"]
        
        if additional_data.get("weather"):
            weather_data = additional_data["weather"]
            game_summary["weather"] = weather_data.get("weather")
        
        return game_summary

