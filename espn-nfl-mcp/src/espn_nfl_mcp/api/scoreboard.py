"""ESPN scoreboard API client."""

from typing import Optional, Dict, Any
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.utils import normalize_date, build_url


class ScoreboardAPI:
    """ESPN scoreboard API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize scoreboard API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
        self.base_url = build_url("site", "/apis/site/v2/sports/football/nfl/scoreboard")
    
    async def get_scoreboard(
        self,
        date: Optional[str] = None,
        week: Optional[int] = None,
        season_type: Optional[int] = None,
    ) -> Dict[str, Any]:
        """
        Get NFL scoreboard for a specific date or week.
        
        Args:
            date: Date in YYYYMMDD format or 'today'/'tomorrow' (default: 'today')
            week: Week number (1-18 for regular season, optional)
            season_type: Season type (2=regular, 3=playoffs, optional)
        
        Returns:
            Scoreboard response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If date format is invalid
        """
        # Normalize date input
        if date is None:
            date = "today"
        
        normalized_date = normalize_date(date)
        
        # Build query parameters
        params: Dict[str, Any] = {"dates": normalized_date}
        
        if week is not None:
            if week < 1 or week > 22:
                raise ValueError("Week must be between 1 and 22")
            params["week"] = week
        
        if season_type is not None:
            if season_type not in [2, 3]:
                raise ValueError("Season type must be 2 (regular) or 3 (playoffs)")
            params["seasontype"] = season_type
        
        # Make API request
        return await self.api_client.get(self.base_url, params=params)
    
    def extract_games(self, response: Dict[str, Any]) -> list[Dict[str, Any]]:
        """
        Extract games from scoreboard response.
        
        Args:
            response: Raw API response
        
        Returns:
            List of game dictionaries
        """
        games = []
        
        # ESPN API response structure: response["events"]
        events = response.get("events", [])
        
        for event in events:
            competition = event.get("competitions", [{}])[0]
            competitors = competition.get("competitors", [])
            
            if len(competitors) < 2:
                continue
            
            # Extract home and away teams
            home_team = None
            away_team = None
            
            for competitor in competitors:
                if competitor.get("homeAway") == "home":
                    home_team = {
                        "id": competitor.get("id"),
                        "name": competitor.get("team", {}).get("displayName", ""),
                        "abbreviation": competitor.get("team", {}).get("abbreviation", ""),
                        "score": int(competitor.get("score", 0)),
                    }
                elif competitor.get("homeAway") == "away":
                    away_team = {
                        "id": competitor.get("id"),
                        "name": competitor.get("team", {}).get("displayName", ""),
                        "abbreviation": competitor.get("team", {}).get("abbreviation", ""),
                        "score": int(competitor.get("score", 0)),
                    }
            
            if not home_team or not away_team:
                continue
            
            # Extract game status
            status = competition.get("status", {})
            status_type = status.get("type", {})
            
            # Extract weather (if available)
            weather = competition.get("weather", {})
            weather_data = None
            if weather:
                weather_data = {
                    "display_name": weather.get("displayName"),
                    "temperature": weather.get("temperature"),
                    "wind_speed": weather.get("windSpeed"),
                    "wind_direction": weather.get("windDirection"),
                    "condition_id": weather.get("conditionId"),
                }
            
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
            
            # Extract date and time
            date_str = competition.get("date", "")
            
            game = {
                "event_id": event.get("id", ""),
                "name": event.get("name", ""),
                "short_name": event.get("shortName", ""),
                "date": date_str,
                "home_team": home_team,
                "away_team": away_team,
                "status": {
                    "type": status_type.get("name", ""),
                    "detail": status_type.get("detail", ""),
                    "clock": status.get("clock"),
                    "period": status.get("period"),
                },
                "weather": weather_data,
                "venue": venue_data,
            }
            
            # Extract week and season info if available
            if "week" in event:
                game["week"] = event["week"].get("number")
            if "season" in event:
                game["season"] = event["season"].get("year")
                game["season_type"] = event["season"].get("type")
            
            games.append(game)
        
        return games

