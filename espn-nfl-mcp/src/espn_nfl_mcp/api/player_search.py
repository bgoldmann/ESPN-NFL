"""ESPN player search API client."""

from typing import Optional, Dict, Any, List
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.utils import validate_team_id, build_url


class PlayerSearchAPI:
    """ESPN player search API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize player search API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
        # Try multiple possible endpoints for player search
        # sports_core endpoint with search parameter works!
        self.base_urls = [
            build_url("sports_core", "/v2/sports/football/leagues/nfl/athletes"),  # This one works!
            build_url("site", "/apis/site/v2/sports/football/nfl/athletes"),
            build_url("site", "/apis/site/v2/sports/football/nfl/players"),
        ]
    
    async def search_players(
        self, query: str, team_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Search for NFL players by name.
        
        Args:
            query: Player name to search for
            team_id: ESPN team ID (optional, filters by team)
        
        Returns:
            Player search response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If team_id format is invalid
        """
        # Build query parameters
        # sports_core endpoint uses "search" parameter
        params: Dict[str, Any] = {}
        
        # Try multiple parameter formats (search works for sports_core)
        params_options = [
            {"search": query},  # This works for sports_core endpoint
            {"q": query},
            {"query": query},
            {"name": query},
        ]
        
        if team_id:
            if not validate_team_id(team_id):
                raise ValueError(f"Invalid team_id format: {team_id}")
            # Try different team parameter names
            for p in params_options:
                p["team"] = team_id
                p["teamId"] = team_id
        
        # Try each endpoint and parameter combination
        last_error = None
        for base_url in self.base_urls:
            for params in params_options:
                try:
                    response = await self.api_client.get(base_url, params=params)
                    # If we get a response with data, return it
                    if response and (response.get("items") or response.get("athletes") or response.get("data")):
                        # Check if items array has actual data (not just $ref references)
                        items = response.get("items", [])
                        if isinstance(items, list) and len(items) > 0:
                            # Check if items have actual data (not just $ref)
                            has_data = False
                            for item in items[:5]:  # Check first 5 items
                                if isinstance(item, dict):
                                    # If item has displayName or id (not just $ref), it has data
                                    if item.get("displayName") or (item.get("id") and not item.get("$ref")):
                                        has_data = True
                                        break
                            if has_data:
                                return response
                            # If items are $ref only, try following references (but limit to avoid too many requests)
                            # For now, skip and use roster fallback instead
                except Exception as e:
                    last_error = e
                    continue
        
        # If all endpoints fail, try fallback: search through team roster
        # This is useful when search endpoint doesn't work or for team-specific searches
        if team_id:
            try:
                # Get team roster and filter by name
                from espn_nfl_mcp.api.roster import RosterAPI
                roster_api = RosterAPI(self.api_client)
                roster_response = await roster_api.get_roster(team_id)
                # Return roster structure for filtering
                return roster_response
            except Exception:
                pass
        elif not team_id and query:
            # If no team_id but we have a query, try searching popular teams
            # This is a fallback when API search returns $ref only or doesn't work
            # Popular teams: Chiefs, Bills, Cowboys, 49ers, Eagles, Ravens, Dolphins, etc.
            popular_teams = ["12", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "33", "34"]
            query_lower = query.lower().strip()
            query_words = query_lower.split()
            
            # Try first few popular teams (limit to avoid too many requests)
            for team_id_try in popular_teams[:10]:  # Try first 10 teams for better coverage
                try:
                    from espn_nfl_mcp.api.roster import RosterAPI
                    roster_api = RosterAPI(self.api_client)
                    roster_response = await roster_api.get_roster(team_id_try)
                    
                    # Check if query matches any player in this roster
                    athletes = roster_response.get("athletes", [])
                    for group in athletes:
                        if isinstance(group, dict) and "items" in group:
                            for player in group["items"]:
                                if isinstance(player, dict):
                                    name = player.get("displayName", "") or player.get("fullName", "")
                                    first_name = player.get("firstName", "")
                                    last_name = player.get("lastName", "")
                                    
                                    # Better matching: check all name parts
                                    name_lower = name.lower()
                                    if (query_lower in name_lower or 
                                        (last_name and query_lower == last_name.lower()) or
                                        (first_name and query_lower == first_name.lower()) or
                                        all(word in name_lower for word in query_words)):
                                        # Found a match! Return this roster
                                        return roster_response
                except Exception:
                    continue
        
        # Return empty structure if all attempts fail
        return {"items": [], "athletes": [], "data": [], "count": 0}
    
    def extract_search_results(
        self, response: Dict[str, Any], query: str
    ) -> Dict[str, Any]:
        """
        Extract search results from API response.
        
        Args:
            response: Raw API response
            query: Original search query
        
        Returns:
            Search results data dictionary
        """
        players = []
        
        # Extract players from response - try multiple paths
        items = response.get("items", [])
        if not items or not isinstance(items, list):
            items = response.get("athletes", [])
        if not items or not isinstance(items, list):
            items = response.get("data", [])
        if not items or not isinstance(items, list):
            # If it's a roster response, extract athletes (flatten athletes[].items[])
            if "athletes" in response:
                athletes_raw = response["athletes"]
                if isinstance(athletes_raw, list):
                    # Flatten roster structure: athletes[] -> {position: "...", items: [{player data}]}
                    items = []
                    for athlete_group in athletes_raw:
                        if isinstance(athlete_group, dict) and "items" in athlete_group:
                            items.extend(athlete_group["items"])
            elif "team" in response:
                team = response["team"]
                if isinstance(team, dict):
                    athletes_raw = team.get("athletes", [])
                    if isinstance(athletes_raw, list):
                        # Flatten roster structure
                        items = []
                        for athlete_group in athletes_raw:
                            if isinstance(athlete_group, dict) and "items" in athlete_group:
                                items.extend(athlete_group["items"])
        
        if not isinstance(items, list):
            items = []
        
        # Normalize query for matching
        query_lower = query.lower().strip()
        
        # If query is empty, return all items
        if not query_lower:
            items_to_process = items
        else:
            items_to_process = items
        
        for item in items_to_process:
            if not isinstance(item, dict):
                continue
                
            # Extract player information - try multiple paths
            athlete = item.get("athlete", {})
            if not athlete or not isinstance(athlete, dict):
                athlete = item  # Sometimes athlete info is directly in item
            
            player_id = athlete.get("id", "")
            display_name = athlete.get("displayName", "")
            first_name = athlete.get("firstName", "")
            last_name = athlete.get("lastName", "")
            
            # Build full name
            full_name = display_name or f"{first_name} {last_name}".strip()
            if not full_name:
                continue  # Skip if no name
            
            # Calculate match score (simple relevance) if query provided
            match_score = 100  # Default score if no query
            if query_lower:
                full_name_lower = full_name.lower()
                
                if query_lower == full_name_lower:
                    match_score = 100
                elif query_lower in full_name_lower:
                    match_score = 80
                elif any(
                    name.lower().startswith(query_lower)
                    for name in [first_name, last_name]
                    if name
                ):
                    match_score = 60
                elif any(
                    query_lower in name.lower()
                    for name in [first_name, last_name]
                    if name
                ):
                    match_score = 40
                else:
                    # No match, skip if query provided
                    continue
            
            # Extract team
            team = athlete.get("team", {})
            if not isinstance(team, dict):
                team = item.get("team", {})
            
            team_id = team.get("id", "") if isinstance(team, dict) else ""
            team_name = team.get("displayName", "") if isinstance(team, dict) else ""
            
            # Extract position
            position = athlete.get("position", {})
            if isinstance(position, dict):
                position_abbr = position.get("abbreviation", "")
                position_name = position.get("displayName", "")
            else:
                position_abbr = ""
                position_name = ""
            
            # Extract jersey
            jersey = athlete.get("jersey", "")
            
            players.append({
                "athlete_id": str(player_id) if player_id else "",
                "name": full_name,
                "first_name": first_name or "",
                "last_name": last_name or "",
                "team_id": str(team_id) if team_id else "",
                "team_name": team_name or "",
                "position": position_abbr or "",
                "position_name": position_name or "",
                "jersey": str(jersey) if jersey else "",
                "match_score": match_score,
            })
        
        # Sort by match score (highest first) if query provided
        if query_lower:
            players.sort(key=lambda x: x["match_score"], reverse=True)
        
        return {
            "query": query,
            "count": len(players),
            "players": players,
        }

