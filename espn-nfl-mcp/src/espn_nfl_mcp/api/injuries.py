"""ESPN injuries API client."""

from typing import Optional, Dict, Any, List
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.utils import validate_team_id, build_url


class InjuriesAPI:
    """ESPN injuries API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize injuries API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
        self.base_url = build_url("site", "/apis/site/v2/sports/football/nfl/injuries")
    
    async def get_injuries(self, team_id: Optional[str] = None) -> Dict[str, Any]:
        """
        Get NFL injury reports.
        
        Args:
            team_id: ESPN team ID (optional, filters by team)
        
        Returns:
            Injuries response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If team_id format is invalid
        """
        # Build query parameters
        params: Dict[str, Any] = {}
        
        if team_id:
            if not validate_team_id(team_id):
                raise ValueError(f"Invalid team_id format: {team_id}")
            params["team"] = team_id
        
        # Make API request
        return await self.api_client.get(self.base_url, params=params)
    
    def extract_injuries(self, response: Dict[str, Any]) -> Dict[str, Any]:
        """
        Extract injuries from API response.
        
        Args:
            response: Raw API response
        
        Returns:
            Injuries data dictionary
        """
        injuries_list = []
        
        # Extract injuries from response
        # Structure may vary - try multiple paths
        items = response.get("injuries", [])
        if not items or not isinstance(items, list):
            items = response.get("items", [])
        if not items or not isinstance(items, list):
            items = response.get("data", [])
        if not items or not isinstance(items, list):
            # Try teams structure - injuries might be organized by team
            teams = response.get("teams", [])
            if isinstance(teams, list):
                for team_data in teams:
                    if isinstance(team_data, dict):
                        team_injuries = team_data.get("injuries", [])
                        if isinstance(team_injuries, list):
                            items.extend(team_injuries)
        
        if not isinstance(items, list):
            items = []
        
        for item in items:
            if not isinstance(item, dict):
                continue
                
            # Extract player information - try multiple paths
            athlete = item.get("athlete", {})
            if not athlete or not isinstance(athlete, dict):
                athlete = item.get("player", {})
            if not athlete or not isinstance(athlete, dict):
                # Sometimes athlete info is directly in item
                athlete = item
            
            player_id = athlete.get("id", "")
            player_name = athlete.get("displayName", athlete.get("displayName", ""))
            if not player_name:
                # Try firstName/lastName
                first_name = athlete.get("firstName", "")
                last_name = athlete.get("lastName", "")
                player_name = f"{first_name} {last_name}".strip()
            
            # Extract position
            position = athlete.get("position", {})
            if isinstance(position, dict):
                position_abbr = position.get("abbreviation", "")
            else:
                position_abbr = ""
            
            # Extract team - try multiple paths
            team = item.get("team", {})
            if not team or not isinstance(team, dict):
                team = athlete.get("team", {})
            
            team_id = team.get("id", "") if isinstance(team, dict) else ""
            team_name = team.get("displayName", "") if isinstance(team, dict) else ""
            
            # Extract injury information - try multiple paths
            injury = item.get("injury", {})
            if not injury or not isinstance(injury, dict):
                injury = item.get("status", {})
            if not isinstance(injury, dict):
                injury = {}
            
            # Extract status - try multiple paths
            status_name = ""
            practice_status = item.get("practiceStatus", {})
            if isinstance(practice_status, dict):
                status_name = practice_status.get("name", "") or practice_status.get("displayName", "")
            
            if not status_name:
                injury_status = injury.get("status", {}) if isinstance(injury, dict) else {}
                if isinstance(injury_status, dict):
                    status_type = injury_status.get("type", {})
                    if isinstance(status_type, dict):
                        status_name = status_type.get("name", "")
                    else:
                        status_name = str(status_type) if status_type else ""
                elif isinstance(injury_status, str):
                    status_name = injury_status
            
            if not status_name:
                status_name = item.get("status", "") or ""
            
            # Extract injury type - try multiple paths
            injury_type = ""
            if isinstance(injury, dict):
                injury_type = injury.get("type", "") or injury.get("injuryType", "") or injury.get("bodyPart", "")
            if not injury_type:
                injury_type = item.get("injuryType", "") or item.get("bodyPart", "") or ""
            
            # Extract date - try multiple paths
            injury_date = ""
            if isinstance(injury, dict):
                injury_date = injury.get("date", "") or injury.get("injuryDate", "") or injury.get("reportDate", "")
            if not injury_date:
                injury_date = item.get("date", "") or item.get("injuryDate", "") or item.get("reportDate", "") or ""
            
            # Only add if we have at least player_id or player_name
            if player_id or player_name:
                injuries_list.append({
                    "player_id": str(player_id) if player_id else "",
                    "player_name": player_name or "",
                    "position": position_abbr or "",
                    "team_id": str(team_id) if team_id else "",
                    "team_name": team_name or "",
                    "status": status_name or "",
                    "injury_type": injury_type or "",
                    "injury_date": injury_date or "",
                    # Include practice status details if available
                    "practice_status": practice_status.get("name", "") if isinstance(practice_status, dict) else "",
                })
        
        return {
            "count": len(injuries_list),
            "injuries": injuries_list,
        }

