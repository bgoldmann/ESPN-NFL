"""ESPN standings API client."""

from typing import Optional, Dict, Any
from datetime import datetime
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.utils import build_url


class StandingsAPI:
    """ESPN standings API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize standings API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
        self.base_url = build_url("site", "/apis/site/v2/sports/football/nfl/standings")
    
    async def get_standings(
        self,
        season: Optional[int] = None,
        season_type: Optional[int] = None,
    ) -> Dict[str, Any]:
        """
        Get NFL standings for a specific season.
        
        Args:
            season: NFL season year (default: current year)
            season_type: Season type (2=regular, 3=playoffs, default: 2)
        
        Returns:
            Standings response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If parameters are invalid
        """
        # Build query parameters
        # ESPN API typically requires season parameter for standings
        params: Dict[str, Any] = {}
        
        # Always include season - required for standings
        # If season not provided or is future season, try current/previous season
        if season is None:
            season = datetime.now().year
        
        # If requesting future season, fall back to current season
        # ESPN may not have standings for future seasons yet
        current_year = datetime.now().year
        if season > current_year:
            season = current_year
        elif season < current_year - 1:
            # Don't go too far back, but allow previous season
            pass
        
        params["season"] = season
        
        if season_type is not None:
            if season_type not in [2, 3]:
                raise ValueError("Season type must be 2 (regular) or 3 (playoffs)")
            params["seasontype"] = season_type
        else:
            # Default to regular season if not specified
            params["seasontype"] = 2
        
        # Make API request
        response = await self.api_client.get(self.base_url, params=params)
        
        # If response only has fullViewLink (no actual data), try without season params
        if response and "fullViewLink" in response and "children" not in response:
            # Try without season params to get current season
            try:
                current_response = await self.api_client.get(self.base_url, params={})
                if current_response and "children" in current_response:
                    return current_response
            except Exception:
                pass
        
        return response
    
    def extract_standings(self, response: Dict[str, Any]) -> Dict[str, Any]:
        """
        Extract standings from API response.
        
        Args:
            response: Raw API response
        
        Returns:
            Organized standings dictionary
        """
        standings_data = {
            "conferences": {},
            "season": None,
            "season_type": None,
        }
        
        # Extract children (conferences)
        # ESPN standings structure: response -> children[] (conferences) -> children[] (divisions) -> standings.entries[] (teams)
        children = response.get("children", [])
        
        # If no children, try alternate structures
        if not children or not isinstance(children, list):
            # Try alternate structure - sometimes standings are at root level
            if "conferences" in response:
                children = response["conferences"] if isinstance(response["conferences"], list) else []
            elif "standings" in response:
                standings_obj = response["standings"]
                if isinstance(standings_obj, dict):
                    children = standings_obj.get("children", [])
        
        if not isinstance(children, list):
            children = []
        
        # Process each conference
        for conference in children:
            if not isinstance(conference, dict):
                continue
                
            conference_id = conference.get("id")
            conference_name = conference.get("name", "")
            conference_abbr = conference.get("abbreviation", "")
            
            # Skip if no conference ID or name
            if not conference_id or not conference_abbr:
                continue
            
            # Extract divisions (conference.children)
            divisions = []
            conference_children = conference.get("children", [])
            if not isinstance(conference_children, list):
                conference_children = []
            
            for division in conference_children:
                if not isinstance(division, dict):
                    continue
                    
                division_id = division.get("id")
                division_name = division.get("name", "")
                division_abbr = division.get("abbreviation", "")
                
                # Extract teams in division (division.standings.entries)
                division_standings = division.get("standings", {})
                if not isinstance(division_standings, dict):
                    division_standings = {}
                    
                entries = division_standings.get("entries", [])
                if not isinstance(entries, list):
                    entries = []
                
                teams = []
                for entry in entries:
                    if not isinstance(entry, dict):
                        continue
                        
                    team = entry.get("team", {})
                    if not isinstance(team, dict):
                        continue
                        
                    stats = entry.get("stats", [])
                    if not isinstance(stats, list):
                        stats = []
                    
                    # Extract key statistics
                    stats_dict = {}
                    for stat in stats:
                        if not isinstance(stat, dict):
                            continue
                        stat_name = stat.get("name", "")
                        stat_value = stat.get("value", 0)
                        stat_display = stat.get("displayValue", "")
                        stats_dict[stat_name] = {
                            "value": stat_value,
                            "display": stat_display
                        }
                    
                    # Get team basic info
                    team_id = team.get("id")
                    team_name = team.get("displayName", "")
                    team_abbr = team.get("abbreviation", "")
                    
                    if team_id:
                        teams.append({
                            "team_id": str(team_id) if team_id else "",
                            "name": team_name or "",
                            "abbreviation": team_abbr or "",
                            "stats": stats_dict,
                        })
                
                # Only add division if it has teams
                if teams:
                    divisions.append({
                        "division_id": str(division_id) if division_id else "",
                        "name": division_name or "",
                        "abbreviation": division_abbr or "",
                        "teams": teams,
                    })
            
            # Only add conference if it has divisions
            if divisions and conference_abbr:
                standings_data["conferences"][conference_abbr] = {
                    "conference_id": str(conference_id) if conference_id else "",
                    "name": conference_name or "",
                    "abbreviation": conference_abbr or "",
                    "divisions": divisions,
                }
        
        # Extract season info if available
        if "season" in response:
            standings_data["season"] = response["season"].get("year")
            standings_data["season_type"] = response["season"].get("type")
        
        return standings_data

