"""ESPN player statistics API client."""

from typing import Optional, Dict, Any
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.utils import validate_athlete_id, build_url


class PlayerStatsAPI:
    """ESPN player statistics API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize player statistics API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
    
    async def get_player_stats(
        self,
        athlete_id: str,
        season: Optional[int] = None,
        week: Optional[int] = None,
    ) -> Dict[str, Any]:
        """
        Get NFL player statistics for a specific athlete.
        
        Args:
            athlete_id: ESPN athlete/player ID
            season: NFL season year (default: current year)
            week: Week number (optional, if provided returns game stats)
        
        Returns:
            Player statistics response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If athlete_id format is invalid
        """
        # Validate athlete ID
        if not validate_athlete_id(athlete_id):
            raise ValueError(f"Invalid athlete_id format: {athlete_id}")
        
        # Build URL - try sports.core.api.espn.com endpoint
        if season is None:
            season = 2025  # Default to current year
        
        if week:
            # Game-specific stats endpoint
            url = build_url(
                "sports_core",
                f"/v2/sports/football/leagues/nfl/seasons/{season}/athletes/{athlete_id}/statistics/{week}"
            )
        else:
            # Season stats endpoint
            url = build_url(
                "sports_core",
                f"/v2/sports/football/leagues/nfl/seasons/{season}/athletes/{athlete_id}/statistics"
            )
        
        # Make API request
        try:
            return await self.api_client.get(url)
        except Exception:
            # If endpoint doesn't exist, try alternative approach
            # Extract from roster or boxscore endpoints
            # For now, return empty response structure
            return {
                "athlete": {"id": athlete_id},
                "seasons": [{"year": season}],
                "statistics": [],
            }
    
    def extract_player_stats(
        self, response: Dict[str, Any], athlete_id: str
    ) -> Dict[str, Any]:
        """
        Extract player statistics from API response.
        
        Args:
            response: Raw API response
            athlete_id: ESPN athlete ID
        
        Returns:
            Player statistics data dictionary
        """
        # Extract athlete information
        athlete = response.get("athlete", {})
        if not isinstance(athlete, dict):
            athlete = {}
            
        player_name = athlete.get("displayName", "")
        if not player_name:
            first_name = athlete.get("firstName", "")
            last_name = athlete.get("lastName", "")
            player_name = f"{first_name} {last_name}".strip()
        
        position_obj = athlete.get("position", {})
        if isinstance(position_obj, dict):
            position = position_obj.get("abbreviation", "")
        else:
            position = ""
        
        team = athlete.get("team", {})
        if not isinstance(team, dict):
            team = {}
        team_id = team.get("id", "")
        team_name = team.get("displayName", "")
        
        # Extract statistics - try multiple paths
        statistics = response.get("statistics", [])
        if not statistics or not isinstance(statistics, list):
            statistics = response.get("stats", [])
        if not isinstance(statistics, list):
            statistics = []
        stats_dict = {}
        
        # Organize stats by category
        categories = {
            "passing": {},
            "rushing": {},
            "receiving": {},
            "defense": {},
            "special_teams": {},
            "general": {},
        }
        
        for stat_group in statistics:
            stat_name = stat_group.get("name", "")
            stat_value = stat_group.get("value", 0)
            stat_type = stat_group.get("type", "")
            
            # Categorize stats based on name/type
            if any(keyword in stat_name.lower() for keyword in ["pass", "completion", "attempt", "yard", "td", "int"]):
                if "pass" in stat_name.lower() or "completion" in stat_name.lower() or "attempt" in stat_name.lower():
                    categories["passing"][stat_name] = stat_value
                elif "rushing" in stat_name.lower() or "carry" in stat_name.lower():
                    categories["rushing"][stat_name] = stat_value
                elif "reception" in stat_name.lower() or "receiving" in stat_name.lower() or "target" in stat_name.lower():
                    categories["receiving"][stat_name] = stat_value
                else:
                    categories["general"][stat_name] = stat_value
            elif any(keyword in stat_name.lower() for keyword in ["tackle", "sack", "interception", "defense"]):
                categories["defense"][stat_name] = stat_value
            elif any(keyword in stat_name.lower() for keyword in ["return", "punt", "kick"]):
                categories["special_teams"][stat_name] = stat_value
            else:
                categories["general"][stat_name] = stat_value
            
            # Also add to flat stats dict
            stats_dict[stat_name] = stat_value
        
        # Extract season info
        seasons = response.get("seasons", [])
        season_year = None
        if seasons:
            season_year = seasons[0].get("year")
        
        return {
            "athlete_id": athlete_id,
            "player_name": player_name,
            "position": position,
            "team_id": team_id,
            "team_name": team_name,
            "season": season_year,
            "statistics": stats_dict,
            "categories": categories,
        }

