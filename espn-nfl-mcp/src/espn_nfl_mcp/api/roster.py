"""ESPN roster API client."""

from typing import Dict, Any
from datetime import datetime
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.utils import validate_team_id, build_url


class RosterAPI:
    """ESPN roster API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize roster API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
    
    async def get_roster(self, team_id: str) -> Dict[str, Any]:
        """
        Get NFL team roster.
        
        Args:
            team_id: ESPN team ID
        
        Returns:
            Roster response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If team_id format is invalid
        """
        # Validate team ID
        if not validate_team_id(team_id):
            raise ValueError(f"Invalid team_id format: {team_id}")
        
        # Build URL
        url = build_url("site", f"/apis/site/v2/sports/football/nfl/teams/{team_id}/roster")
        
        # Make API request
        return await self.api_client.get(url)
    
    def extract_roster(self, response: Dict[str, Any], team_id: str) -> Dict[str, Any]:
        """
        Extract roster from API response.
        
        Args:
            response: Raw API response
            team_id: ESPN team ID
        
        Returns:
            Roster data dictionary
        """
        team_info = response.get("team", {})
        if not isinstance(team_info, dict):
            team_info = {}
        team_name = team_info.get("displayName", "")
        
        # Extract athletes (players)
        # ESPN roster structure: response -> athletes[] -> {position: "...", items: [{player data}]}
        # OR: response -> athletes[] -> [{player data}]
        athletes_raw = response.get("athletes", [])
        if not athletes_raw and "team" in response and isinstance(response["team"], dict):
            athletes_raw = response["team"].get("athletes", [])
        if not athletes_raw and "roster" in response:
            athletes_raw = response["roster"].get("athletes", []) if isinstance(response["roster"], dict) else []
        
        if not isinstance(athletes_raw, list):
            athletes_raw = []
        
        # Flatten athletes - they may be grouped by position with items arrays
        athletes = []
        for athlete_group in athletes_raw:
            if not isinstance(athlete_group, dict):
                continue
            
            # Check if this is a position group with items array
            if "items" in athlete_group and isinstance(athlete_group["items"], list):
                # Extract all players from items array
                for item in athlete_group["items"]:
                    if isinstance(item, dict):
                        athletes.append(item)
            else:
                # Direct athlete data
                athletes.append(athlete_group)
        
        roster = []
        
        for athlete in athletes:
            if not isinstance(athlete, dict):
                continue
            # Extract player information
            player_id = athlete.get("id", "")
            display_name = athlete.get("displayName", "")
            first_name = athlete.get("firstName", "")
            last_name = athlete.get("lastName", "")
            full_name = athlete.get("fullName", "")
            
            # Use displayName, fullName, or construct from first/last
            if not display_name:
                display_name = full_name or f"{first_name} {last_name}".strip()
            
            # Extract position - can be a dict OR a string (position group like "offense", "defense")
            position_obj = athlete.get("position", {})
            position_abbr = ""
            position_name = ""
            
            if isinstance(position_obj, dict):
                position_abbr = position_obj.get("abbreviation", "")
                position_name = position_obj.get("displayName", "")
            elif isinstance(position_obj, str):
                # Position is just a string (like "offense", "defense")
                # Try to get actual position from nested structure
                pass
            
            # If no position abbreviation, try to get it from links or other fields
            if not position_abbr:
                # Try links to extract position
                links = athlete.get("links", [])
                for link in links:
                    if isinstance(link, dict) and "href" in link:
                        href = link.get("href", "")
                        # Position might be in URL path
            
            # Extract jersey number - may not always be present
            jersey = athlete.get("jersey", "")
            
            # Extract physical attributes
            height_raw = athlete.get("height")
            height = athlete.get("displayHeight", "")
            if not height and height_raw:
                # Convert inches to display format if needed
                height = str(height_raw) if isinstance(height_raw, (int, float)) else str(height_raw)
            
            weight_raw = athlete.get("weight")
            weight = weight_raw
            if weight and isinstance(weight, float):
                weight = int(weight)
            
            # Extract age
            age = athlete.get("age")
            
            # Extract experience/debut year
            debut_year = athlete.get("debutYear")
            experience_years = None
            if debut_year and age:
                try:
                    current_year = datetime.now().year
                    experience_years = current_year - debut_year
                except Exception:
                    pass
            
            # Also check experience dict if available
            if not experience_years:
                experience = athlete.get("experience", {})
                if isinstance(experience, dict):
                    experience_years = experience.get("years")
            
            # Extract status - may not always be present
            status = athlete.get("status", {})
            status_name = "Active"
            if isinstance(status, dict):
                status_type = status.get("type", {})
                if isinstance(status_type, dict):
                    status_name = status_type.get("name", "Active")
                elif status_type:
                    status_name = str(status_type)
            
            # Extract birth info
            birth_place = athlete.get("birthPlace", {})
            
            # Only add player if we have at least an ID or name
            if player_id or display_name or full_name or (first_name and last_name):
                player_data = {
                    "athlete_id": str(player_id) if player_id else "",
                    "name": display_name or full_name or f"{first_name} {last_name}".strip(),
                    "first_name": first_name or "",
                    "last_name": last_name or "",
                    "position": position_abbr or "",
                    "position_name": position_name or "",
                    "jersey": str(jersey) if jersey else "",
                    "height": height or "",
                    "weight": weight,
                    "age": age,
                    "experience": experience_years,
                    "status": status_name or "Active",
                }
                
                if isinstance(birth_place, dict) and birth_place:
                    player_data["birth_city"] = birth_place.get("city", "")
                    player_data["birth_state"] = birth_place.get("state", "")
                    player_data["birth_country"] = birth_place.get("country", "USA")
                
                roster.append(player_data)
        
        return {
            "team_id": team_id,
            "team_name": team_name,
            "roster": roster,
        }

