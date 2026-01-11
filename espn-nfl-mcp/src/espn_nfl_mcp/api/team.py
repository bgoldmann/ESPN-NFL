"""ESPN team API client."""

from typing import Dict, Any
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.utils import validate_team_id, build_url


class TeamAPI:
    """ESPN team API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize team API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
    
    async def get_team(self, team_id: str) -> Dict[str, Any]:
        """
        Get NFL team information.
        
        Args:
            team_id: ESPN team ID
        
        Returns:
            Team response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If team_id format is invalid
        """
        # Validate team ID
        if not validate_team_id(team_id):
            raise ValueError(f"Invalid team_id format: {team_id}")
        
        # Build URL
        url = build_url("site", f"/apis/site/v2/sports/football/nfl/teams/{team_id}")
        
        # Make API request
        return await self.api_client.get(url)
    
    def extract_team_data(self, response: Dict[str, Any]) -> Dict[str, Any]:
        """
        Extract team data from API response.
        
        Args:
            response: Raw API response
        
        Returns:
            Team data dictionary
        """
        team = response.get("team", {})
        
        # Extract venue information
        venue = team.get("venue", {})
        venue_data = None
        if venue:
            venue_data = {
                "id": venue.get("id"),
                "full_name": venue.get("fullName", ""),
                "city": venue.get("address", {}).get("city"),
                "state": venue.get("address", {}).get("state"),
                "capacity": venue.get("capacity"),
            }
        
        return {
            "team_id": team.get("id"),
            "name": team.get("displayName", ""),
            "abbreviation": team.get("abbreviation", ""),
            "location": team.get("location", ""),
            "color": team.get("color"),
            "alternate_color": team.get("alternateColor"),
            "logo": team.get("logo"),
            "venue": venue_data,
            "links": team.get("links", []),
        }

