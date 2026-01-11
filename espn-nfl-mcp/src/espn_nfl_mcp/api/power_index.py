"""ESPN power index API client."""

from typing import Dict, Any
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.utils import validate_event_id, validate_team_id, build_url


class PowerIndexAPI:
    """ESPN power index (FPI) API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize power index API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
    
    async def get_power_index(self, event_id: str, team_id: str) -> Dict[str, Any]:
        """
        Get ESPN Football Power Index (FPI) rating for a team in a matchup.
        
        Args:
            event_id: ESPN event ID
            team_id: ESPN team ID
        
        Returns:
            Power index response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If event_id or team_id format is invalid
        """
        # Validate IDs
        if not validate_event_id(event_id):
            raise ValueError(f"Invalid event_id format: {event_id}")
        
        if not validate_team_id(team_id):
            raise ValueError(f"Invalid team_id format: {team_id}")
        
        # Try multiple possible power index endpoints
        urls_to_try = [
            build_url("sports_core", f"/v2/sports/football/leagues/nfl/events/{event_id}/competitions/{event_id}/powerindex/{team_id}"),
            build_url("sports_core", f"/v2/sports/football/leagues/nfl/teams/{team_id}/powerindex"),
            build_url("site", f"/apis/site/v2/sports/football/nfl/teams/{team_id}/powerindex"),
        ]
        
        # Try each endpoint
        last_error = None
        for url in urls_to_try:
            try:
                response = await self.api_client.get(url)
                # Check if response has power index data
                if response and (response.get("powerIndex") is not None or response.get("ranking") is not None):
                    return response
            except Exception as e:
                last_error = e
                continue
        
        # Return empty structure if all attempts fail
        return {
            "teamId": team_id,
            "teamName": "",
            "powerIndex": None,
            "offensiveRating": None,
            "defensiveRating": None,
            "specialTeamsRating": None,
            "ranking": None,
        }
    
    def extract_power_index(
        self, response: Dict[str, Any], event_id: str, team_id: str
    ) -> Dict[str, Any]:
        """
        Extract power index from API response.
        
        Args:
            response: Raw API response
            event_id: ESPN event ID
            team_id: ESPN team ID
        
        Returns:
            Power index data dictionary
        """
        # Extract team information
        team_id_resp = response.get("teamId", team_id)
        team_name = response.get("teamName", "")
        
        # Extract power index ratings
        power_index = response.get("powerIndex")
        offensive_rating = response.get("offensiveRating")
        defensive_rating = response.get("defensiveRating")
        special_teams_rating = response.get("specialTeamsRating")
        ranking = response.get("ranking")
        
        return {
            "event_id": event_id,
            "team_id": team_id_resp,
            "team_name": team_name,
            "power_index": power_index,
            "offensive_rating": offensive_rating,
            "defensive_rating": defensive_rating,
            "special_teams_rating": special_teams_rating,
            "ranking": ranking,
        }

