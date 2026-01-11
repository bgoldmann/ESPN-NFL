"""ESPN weather API client."""

from typing import Dict, Any, Optional
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.api.summary import SummaryAPI
from espn_nfl_mcp.utils import validate_event_id


class WeatherAPI:
    """ESPN weather API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize weather API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
        self.summary_api = SummaryAPI(api_client)  # Weather is extracted from summary
    
    async def get_weather(self, event_id: str) -> Dict[str, Any]:
        """
        Get NFL game weather conditions for a specific event.
        
        Args:
            event_id: ESPN event ID
        
        Returns:
            Weather response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If event_id format is invalid
        """
        # Weather data is part of the summary endpoint
        # Get summary and extract weather data
        summary_response = await self.summary_api.get_summary(event_id)
        return summary_response
    
    def extract_weather(
        self, response: Dict[str, Any], event_id: str
    ) -> Dict[str, Any]:
        """
        Extract weather from summary response.
        
        Args:
            response: Raw API response (from summary endpoint)
            event_id: ESPN event ID
        
        Returns:
            Weather data dictionary
        """
        # Extract header for game info
        header = response.get("header", {})
        competitions = header.get("competitions", [{}])
        competition = competitions[0] if competitions else {}
        
        # Extract venue
        venue = competition.get("venue", {})
        venue_data = None
        if venue:
            venue_data = {
                "id": venue.get("id"),
                "full_name": venue.get("fullName", ""),
                "city": venue.get("address", {}).get("city"),
                "state": venue.get("address", {}).get("state"),
                "indoor": venue.get("indoor", False),
                "dome": venue.get("dome", False),
            }
        
        # Extract weather from gameInfo
        game_info = response.get("gameInfo", {})
        weather = game_info.get("weather")
        
        # Also check competition level for weather
        if not weather:
            weather = competition.get("weather")
        
        weather_data = None
        if weather:
            weather_data = {
                "display_name": weather.get("displayName"),
                "temperature": weather.get("temperature"),
                "high_temperature": weather.get("highTemperature"),
                "wind_speed": weather.get("windSpeed"),
                "wind_direction": weather.get("windDirection"),
                "condition_id": weather.get("conditionId"),
            }
        
        # Extract game date
        game_date = competition.get("date", "")
        
        # Extract teams for context
        competitors = competition.get("competitors", [])
        teams = []
        for competitor in competitors:
            team = competitor.get("team", {})
            teams.append({
                "team_id": team.get("id"),
                "name": team.get("displayName", ""),
            })
        
        return {
            "event_id": event_id,
            "date": game_date,
            "venue": venue_data,
            "weather": weather_data,
            "teams": teams,
        }

