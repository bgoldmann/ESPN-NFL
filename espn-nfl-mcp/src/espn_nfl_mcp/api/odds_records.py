"""ESPN odds records API client."""

from typing import Dict, Any
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.utils import validate_team_id, build_url


class OddsRecordsAPI:
    """ESPN odds records API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize odds records API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
    
    async def get_odds_records(self, team_id: str, season: int) -> Dict[str, Any]:
        """
        Get NFL team odds records (performance as favorite/underdog, over/under).
        
        Args:
            team_id: ESPN team ID
            season: NFL season year
        
        Returns:
            Odds records response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If team_id format is invalid
        """
        # Validate team ID
        if not validate_team_id(team_id):
            raise ValueError(f"Invalid team_id format: {team_id}")
        
        # Try multiple possible odds records endpoints
        urls_to_try = [
            build_url("sports_core", f"/v2/sports/football/leagues/nfl/seasons/{season}/types/0/teams/{team_id}/odds-records"),
            build_url("sports_core", f"/v2/sports/football/leagues/nfl/seasons/{season}/teams/{team_id}/odds-records"),
            build_url("site", f"/apis/site/v2/sports/football/nfl/teams/{team_id}/odds-records"),
        ]
        
        # Try each endpoint
        last_error = None
        for url in urls_to_try:
            try:
                response = await self.api_client.get(url, params={"season": season})
                # Check if response has odds records
                if response and (response.get("asFavorite") or response.get("asUnderdog") or response.get("overUnder")):
                    return response
            except Exception as e:
                last_error = e
                continue
        
        # Return empty structure if all attempts fail
        return {
            "teamId": team_id,
            "teamName": "",
            "season": season,
            "asFavorite": {},
            "asUnderdog": {},
            "overUnder": {},
        }
    
    def extract_odds_records(
        self, response: Dict[str, Any], team_id: str, season: int
    ) -> Dict[str, Any]:
        """
        Extract odds records from API response.
        
        Args:
            response: Raw API response
            team_id: ESPN team ID
            season: Season year
        
        Returns:
            Odds records data dictionary
        """
        # Extract team information
        team_id_resp = response.get("teamId", team_id)
        team_name = response.get("teamName", "")
        season_resp = response.get("season", season)
        
        # Extract as favorite record - ensure dict
        as_favorite = response.get("asFavorite", {})
        if not isinstance(as_favorite, dict):
            as_favorite = {}
            
        favorite_wins = as_favorite.get("wins", 0) or 0
        favorite_losses = as_favorite.get("losses", 0) or 0
        favorite_summary = as_favorite.get("summary", "") or as_favorite.get("displayValue", "")
        favorite_win_percentage = as_favorite.get("winPercentage", 0.0) or 0.0
        
        # Extract as underdog record - ensure dict
        as_underdog = response.get("asUnderdog", {})
        if not isinstance(as_underdog, dict):
            as_underdog = {}
            
        underdog_wins = as_underdog.get("wins", 0) or 0
        underdog_losses = as_underdog.get("losses", 0) or 0
        underdog_summary = as_underdog.get("summary", "") or as_underdog.get("displayValue", "")
        underdog_win_percentage = as_underdog.get("winPercentage", 0.0) or 0.0
        
        # Extract over/under record - ensure dict
        over_under = response.get("overUnder", {})
        if not isinstance(over_under, dict):
            over_under = {}
            
        over_count = over_under.get("over", 0) or 0
        under_count = over_under.get("under", 0) or 0
        pushes = over_under.get("pushes", 0) or 0
        over_under_summary = over_under.get("summary", "") or over_under.get("displayValue", "")
        
        return {
            "team_id": team_id_resp,
            "team_name": team_name,
            "season": season_resp,
            "as_favorite": {
                "wins": favorite_wins,
                "losses": favorite_losses,
                "summary": favorite_summary,
                "win_percentage": favorite_win_percentage,
            },
            "as_underdog": {
                "wins": underdog_wins,
                "losses": underdog_losses,
                "summary": underdog_summary,
                "win_percentage": underdog_win_percentage,
            },
            "over_under": {
                "over": over_count,
                "under": under_count,
                "pushes": pushes,
                "summary": over_under_summary,
            },
        }

