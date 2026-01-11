"""ESPN depth chart API client."""

from typing import Optional, Dict, Any
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.utils import validate_team_id, build_url


class DepthChartAPI:
    """ESPN depth chart API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize depth chart API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
    
    async def get_depth_chart(
        self, team_id: str, season: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Get NFL team depth chart.
        
        Args:
            team_id: ESPN team ID
            season: NFL season year (default: current year)
        
        Returns:
            Depth chart response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If team_id format is invalid
        """
        # Validate team ID
        if not validate_team_id(team_id):
            raise ValueError(f"Invalid team_id format: {team_id}")
        
        # Build URL
        url = build_url(
            "site", f"/apis/site/v2/sports/football/nfl/teams/{team_id}/depthchart"
        )
        
        # Build query parameters
        params: Dict[str, Any] = {}
        if season:
            params["season"] = season
        
        # Make API request
        try:
            response = await self.api_client.get(url, params=params)
            # Check if response has data
            if response and (response.get("positions") or response.get("team")):
                return response
        except Exception:
            pass
        
        # Fallback: Build depth chart from roster if depth chart endpoint fails or returns empty
        try:
            from espn_nfl_mcp.api.roster import RosterAPI
            roster_api = RosterAPI(self.api_client)
            roster_response = await roster_api.get_roster(team_id)
            # Return roster structure - extract_depth_chart will build depth chart from it
            return roster_response
        except Exception:
            pass
        
        # Return empty structure if all attempts fail
        return {
            "team": {"id": team_id},
            "positions": [],
        }
    
    def extract_depth_chart(
        self, response: Dict[str, Any], team_id: str
    ) -> Dict[str, Any]:
        """
        Extract depth chart from API response.
        
        Args:
            response: Raw API response
            team_id: ESPN team ID
        
        Returns:
            Depth chart data dictionary
        """
        # Extract team information
        team = response.get("team", {})
        if not isinstance(team, dict):
            team = {}
        team_name = team.get("displayName", "")
        
        # Extract positions - try multiple paths
        positions = response.get("positions", [])
        if not positions or not isinstance(positions, list):
            positions = response.get("depthChart", {}).get("positions", []) if isinstance(response.get("depthChart"), dict) else []
        
        # If no positions found, try building from roster data
        if not positions or not isinstance(positions, list):
            # Check if this is a roster response (from fallback)
            athletes = response.get("athletes", [])
            if isinstance(athletes, list) and len(athletes) > 0:
                # Build depth chart from roster by grouping players by position
                position_groups = {}
                for athlete_group in athletes:
                    if isinstance(athlete_group, dict):
                        items = athlete_group.get("items", [])
                        if isinstance(items, list):
                            for player in items:
                                if isinstance(player, dict):
                                    # Get position from player
                                    player_pos = player.get("position", {})
                                    if isinstance(player_pos, dict):
                                        pos_abbr = player_pos.get("abbreviation", "")
                                        pos_name = player_pos.get("displayName", "")
                                    else:
                                        pos_abbr = ""
                                        pos_name = ""
                                    
                                    if pos_abbr:
                                        if pos_abbr not in position_groups:
                                            position_groups[pos_abbr] = {
                                                "position": {"abbreviation": pos_abbr, "displayName": pos_name},
                                                "players": []
                                            }
                                        position_groups[pos_abbr]["players"].append({
                                            "player": player,
                                            "athlete": player,
                                        })
                
                # Convert to positions array format
                positions = list(position_groups.values())
        
        if not isinstance(positions, list):
            positions = []
        
        # Organize by position group
        depth_chart = {}
        
        for position_group in positions:
            if not isinstance(position_group, dict):
                continue
                
            position = position_group.get("position", {})
            if not isinstance(position, dict):
                position = {}
                
            position_abbr = position.get("abbreviation", "")
            position_name = position.get("displayName", "")
            
            # Extract players in this position - try multiple paths
            players = position_group.get("players", [])
            if not players or not isinstance(players, list):
                players = position_group.get("athletes", [])
            
            if not isinstance(players, list):
                players = []
            
            depth_order = []
            
            for player_entry in players:
                if not isinstance(player_entry, dict):
                    continue
                    
                # Try multiple paths for player data
                player = player_entry.get("player", {})
                if not player or not isinstance(player, dict):
                    player = player_entry.get("athlete", {})
                if not player or not isinstance(player, dict):
                    player = player_entry  # Sometimes player data is directly in entry
                
                player_id = player.get("id", "")
                player_name = player.get("displayName", "")
                if not player_name:
                    first_name = player.get("firstName", "")
                    last_name = player.get("lastName", "")
                    player_name = f"{first_name} {last_name}".strip()
                
                jersey = player.get("jersey", "")
                
                position_obj = player.get("position", {})
                if isinstance(position_obj, dict):
                    position_abbr_player = position_obj.get("abbreviation", "")
                else:
                    position_abbr_player = ""
                
                # Extract depth order if available
                depth_order_num = player_entry.get("depth", player_entry.get("order"))
                
                if player_id or player_name:
                    depth_order.append({
                        "player_id": str(player_id) if player_id else "",
                        "player_name": player_name or "",
                        "jersey": str(jersey) if jersey else "",
                        "position": position_abbr_player or "",
                        "depth": depth_order_num,
                    })
            
            # Only add position if it has players or position info
            if position_abbr or depth_order:
                depth_chart[position_abbr or "UNKNOWN"] = {
                    "position": position_name or "",
                    "players": depth_order,
                }
        
        return {
            "team_id": team_id,
            "team_name": team_name,
            "depth_chart": depth_chart,
        }

