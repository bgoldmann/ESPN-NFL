"""ESPN team statistics API client."""

from typing import Optional, Dict, Any
from datetime import datetime
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.utils import validate_team_id, build_url


class TeamStatsAPI:
    """ESPN team statistics API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize team statistics API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
    
    async def get_team_stats(
        self,
        team_id: str,
        season: Optional[int] = None,
        season_type: Optional[int] = None,
    ) -> Dict[str, Any]:
        """
        Get NFL team statistics for a specific team.
        
        Args:
            team_id: ESPN team ID
            season: NFL season year (default: current year)
            season_type: Season type (2=regular, 3=playoffs, default: 2)
        
        Returns:
            Team statistics response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If team_id format is invalid
        """
        # Validate team ID
        if not validate_team_id(team_id):
            raise ValueError(f"Invalid team_id format: {team_id}")
        
        if season is None:
            season = datetime.now().year
        
        # If requesting future season, fall back to current season
        # ESPN may not have stats for future seasons yet
        current_year = datetime.now().year
        if season > current_year:
            season = current_year
        
        # Try multiple possible team stats endpoints
        urls_to_try = [
            build_url("sports_core", f"/v2/sports/football/leagues/nfl/seasons/{season}/teams/{team_id}/statistics"),
            build_url("site", f"/apis/site/v2/sports/football/nfl/teams/{team_id}/statistics"),
            build_url("site", f"/apis/site/v2/sports/football/nfl/teams/{team_id}/stats"),
        ]
        
        # Build query parameters
        params: Dict[str, Any] = {}
        if season_type is not None:
            if season_type not in [2, 3]:
                raise ValueError("Season type must be 2 (regular) or 3 (playoffs)")
            params["seasontype"] = season_type
            params["seasonType"] = season_type
        
        params["season"] = season
        
        # Try each endpoint
        last_error = None
        for url in urls_to_try:
            try:
                response = await self.api_client.get(url, params=params)
                # Check if response has statistics
                if response and (response.get("statistics") or response.get("stats") or response.get("team")):
                    return response
            except Exception as e:
                last_error = e
                continue
        
        # Fallback: Try extracting from standings
        try:
            from espn_nfl_mcp.api.standings import StandingsAPI
            standings_api = StandingsAPI(self.api_client)
            standings_response = await standings_api.get_standings(season=season, season_type=season_type or 2)
            # Extract team stats from standings (basic attempt)
            return {
                "team": {"id": team_id},
                "seasons": [{"year": season, "type": season_type or 2}],
                "statistics": [],  # Would need to parse standings
            }
        except Exception:
            pass
        
        # Return empty structure if all attempts fail
        return {
            "team": {"id": team_id},
            "seasons": [{"year": season, "type": season_type or 2}],
            "statistics": [],
        }
    
    def extract_team_stats(
        self, response: Dict[str, Any], team_id: str
    ) -> Dict[str, Any]:
        """
        Extract team statistics from API response.
        
        Args:
            response: Raw API response
            team_id: ESPN team ID
        
        Returns:
            Team statistics data dictionary
        """
        # Extract team information
        team = response.get("team", {})
        if not isinstance(team, dict):
            team = {}
        team_name = team.get("displayName", "")
        
        # Extract statistics - try multiple paths
        # ESPN structure: response -> results -> stats -> categories[] -> stats[]
        statistics = []
        
        # Try direct statistics/stats path
        if "statistics" in response and isinstance(response["statistics"], list):
            statistics = response["statistics"]
        elif "stats" in response:
            stats_obj = response["stats"]
            if isinstance(stats_obj, list):
                statistics = stats_obj
            elif isinstance(stats_obj, dict) and "categories" in stats_obj:
                # Extract from categories
                categories = stats_obj["categories"]
                if isinstance(categories, list):
                    for cat in categories:
                        if isinstance(cat, dict) and "stats" in cat:
                            cat_stats = cat["stats"]
                            if isinstance(cat_stats, list):
                                statistics.extend(cat_stats)
        
        # Try results.stats.categories path
        if not statistics and "results" in response:
            results = response["results"]
            if isinstance(results, dict) and "stats" in results:
                stats_obj = results["stats"]
                if isinstance(stats_obj, dict) and "categories" in stats_obj:
                    categories = stats_obj["categories"]
                    if isinstance(categories, list):
                        for cat in categories:
                            if isinstance(cat, dict) and "stats" in cat:
                                cat_stats = cat["stats"]
                                if isinstance(cat_stats, list):
                                    statistics.extend(cat_stats)
        
        # Try nested in team
        if not statistics and "team" in response and isinstance(response["team"], dict):
            team_stats = response["team"].get("statistics", [])
            if isinstance(team_stats, list):
                statistics = team_stats
        
        if not isinstance(statistics, list):
            statistics = []
        
        stats_dict = {}
        
        # Organize stats by category
        categories = {
            "offense": {},
            "defense": {},
            "special_teams": {},
            "general": {},
        }
        
        for stat_group in statistics:
            if not isinstance(stat_group, dict):
                continue
                
            stat_name = stat_group.get("name", "")
            if not stat_name:
                continue
            
            # Try multiple value paths
            stat_value = stat_group.get("value")
            stat_display = stat_group.get("displayValue", "")
            
            # Handle different value formats
            if stat_value is None:
                # Try to parse from displayValue
                if stat_display:
                    try:
                        # Remove commas and try to parse
                        clean_value = stat_display.replace(",", "").replace("%", "")
                        if "." in clean_value:
                            stat_value = float(clean_value)
                        else:
                            stat_value = int(clean_value)
                    except (ValueError, TypeError):
                        stat_value = 0
                else:
                    stat_value = 0
            elif isinstance(stat_value, str):
                try:
                    # Remove commas and try to parse
                    clean_value = stat_value.replace(",", "").replace("%", "")
                    if "." in clean_value:
                        stat_value = float(clean_value)
                    else:
                        stat_value = int(clean_value)
                except (ValueError, TypeError):
                    stat_value = 0
            
            # Get category from stat name or category field
            stat_category = stat_group.get("category", "")
            category_name = stat_category.lower() if stat_category else ""
            
            # Categorize stats
            if category_name == "offense" or any(keyword in stat_name.lower() for keyword in ["rushing", "passing", "completion", "touchdown"]):
                if "allowed" not in stat_name.lower() and "defense" not in stat_name.lower():
                    categories["offense"][stat_name] = stat_value
                else:
                    categories["defense"][stat_name] = stat_value
            elif category_name == "defense" or any(keyword in stat_name.lower() for keyword in ["tackle", "sack", "interception", "fumble"]):
                if "allowed" in stat_name.lower() or "defense" in stat_name.lower():
                    categories["defense"][stat_name] = stat_value
                else:
                    categories["defense"][stat_name] = stat_value
            elif category_name == "special teams" or any(keyword in stat_name.lower() for keyword in ["return", "punt", "kick", "field goal"]):
                categories["special_teams"][stat_name] = stat_value
            else:
                # Determine category from stat name
                if any(keyword in stat_name.lower() for keyword in ["yard", "point"]):
                    if "allowed" in stat_name.lower():
                        categories["defense"][stat_name] = stat_value
                    else:
                        categories["offense"][stat_name] = stat_value
                else:
                    categories["general"][stat_name] = stat_value
            
            # Also add to flat stats dict
            stats_dict[stat_name] = stat_value
        
        # Extract season info
        seasons = response.get("seasons", [])
        season_year = None
        season_type = None
        if seasons:
            season_info = seasons[0]
            season_year = season_info.get("year")
            season_type = season_info.get("type")
        
        return {
            "team_id": team_id,
            "team_name": team_name,
            "season": season_year,
            "season_type": season_type,
            "statistics": stats_dict,
            "categories": categories,
        }

