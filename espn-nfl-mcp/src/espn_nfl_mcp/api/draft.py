"""ESPN draft API client."""

from typing import Optional, Dict, Any, List
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.utils import validate_team_id, build_url


class DraftAPI:
    """ESPN draft API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize draft API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
    
    async def get_draft(
        self, year: int, team_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Get NFL draft information for a specific year.
        
        Args:
            year: NFL draft year
            team_id: ESPN team ID (optional, filters by team)
        
        Returns:
            Draft response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If team_id format is invalid
        """
        # Validate team_id if provided
        if team_id and not validate_team_id(team_id):
            raise ValueError(f"Invalid team_id format: {team_id}")
        
        # Try multiple possible draft endpoints
        urls_to_try = [
            build_url("sports_core", f"/v2/sports/football/leagues/nfl/seasons/{year}/draft"),
            build_url("site", f"/apis/site/v2/sports/football/nfl/draft/{year}"),
            build_url("site", f"/apis/site/v2/sports/football/nfl/seasons/{year}/draft"),
        ]
        
        # Build query parameters
        params: Dict[str, Any] = {}
        if team_id:
            params["team"] = team_id
            params["teamId"] = team_id
        
        # Try each endpoint
        last_error = None
        for url in urls_to_try:
            try:
                response = await self.api_client.get(url, params=params)
                # Check if response has data
                if response and (response.get("picks") or response.get("items") or response.get("draft")):
                    return response
            except Exception as e:
                last_error = e
                continue
        
        # If all endpoints fail, return empty structure
        return {
            "draft": {"year": year},
            "picks": [],
            "items": [],
        }
    
    def extract_draft(
        self, response: Dict[str, Any], year: int
    ) -> Dict[str, Any]:
        """
        Extract draft data from API response.
        
        Args:
            response: Raw API response
            year: Draft year
        
        Returns:
            Draft data dictionary
        """
        picks = []
        
        # Extract draft information - try multiple paths
        draft = response.get("draft", {})
        if not draft or not isinstance(draft, dict):
            draft = {}
        draft_year = draft.get("year", year)
        
        # Extract picks - try multiple paths
        # ESPN draft structure: response -> rounds[] -> picks[]
        picks_list = []
        
        # Try direct picks path
        if "picks" in response:
            picks_list = response["picks"] if isinstance(response["picks"], list) else []
        
        # Try items path
        if not picks_list and "items" in response:
            picks_list = response["items"] if isinstance(response["items"], list) else []
        
        # Try draftPicks path
        if not picks_list and "draftPicks" in response:
            picks_list = response["draftPicks"] if isinstance(response["draftPicks"], list) else []
        
        # Try nested draft.picks path
        if not picks_list and "draft" in response and isinstance(response["draft"], dict):
            picks_list = response["draft"].get("picks", [])
        
        # Try rounds[] -> picks[] structure (most common)
        if not picks_list and "rounds" in response:
            rounds = response["rounds"]
            if isinstance(rounds, list):
                # Extract picks from all rounds
                for round_data in rounds:
                    if isinstance(round_data, dict):
                        round_picks = round_data.get("picks", [])
                        if isinstance(round_picks, list):
                            picks_list.extend(round_picks)
            elif isinstance(rounds, dict):
                # Rounds might be a dict with round numbers as keys
                for round_key, round_data in rounds.items():
                    if isinstance(round_data, dict):
                        round_picks = round_data.get("picks", [])
                        if isinstance(round_picks, list):
                            picks_list.extend(round_picks)
        
        if not isinstance(picks_list, list):
            picks_list = []
        
        for pick in picks_list:
            if not isinstance(pick, dict):
                continue
            # Extract pick information - try multiple field names
            pick_number = pick.get("overallPick") or pick.get("pickNumber") or pick.get("pick") or pick.get("number") or 0
            
            # Extract round number - can be direct or nested in round object
            round_number = 0
            round_obj = pick.get("round", {})
            if isinstance(round_obj, dict):
                round_number = round_obj.get("number") or round_obj.get("roundNumber") or 0
            elif isinstance(round_obj, (int, str)):
                try:
                    round_number = int(round_obj)
                except (ValueError, TypeError):
                    round_number = 0
            
            # If still 0, try direct round field
            if round_number == 0:
                round_number = pick.get("roundNumber") or pick.get("roundNum") or pick.get("round") or 0
                if isinstance(round_number, dict):
                    round_number = round_number.get("number", 0)
            
            # Extract team
            team = pick.get("team", {})
            if not isinstance(team, dict):
                team = {}
            team_id = team.get("id", "")
            team_name = team.get("displayName", "") or team.get("name", "")
            
            # Extract player - try multiple paths
            player = pick.get("athlete", {})
            if not player or not isinstance(player, dict):
                player = pick.get("player", {})
            if not isinstance(player, dict):
                player = {}
                
            player_id = player.get("id", "")
            player_name = player.get("displayName", "") or player.get("name", "")
            if not player_name:
                first_name = player.get("firstName", "")
                last_name = player.get("lastName", "")
                player_name = f"{first_name} {last_name}".strip()
            
            position_obj = player.get("position", {})
            if isinstance(position_obj, dict):
                position = position_obj.get("abbreviation", "")
            else:
                position = ""
            
            # Extract college
            college = pick.get("college", {})
            if not isinstance(college, dict):
                college = {}
            college_name = college.get("name", "") or college.get("displayName", "")
            
            # Extract trade info if available
            trade = pick.get("trade", {})
            if isinstance(trade, dict) and trade:
                traded = True
                from_team = trade.get("fromTeam", {})
                if isinstance(from_team, dict):
                    from_team_name = from_team.get("displayName", "") or from_team.get("name", "")
                else:
                    from_team_name = None
            else:
                traded = False
                from_team_name = None
            
            picks.append({
                "pick_number": pick_number,
                "round": round_number,
                "team_id": team_id,
                "team_name": team_name,
                "player_id": player_id,
                "player_name": player_name,
                "position": position,
                "college": college_name,
                "traded": traded,
                "from_team": from_team_name,
            })
        
        # Sort by pick number
        picks.sort(key=lambda x: x["pick_number"])
        
        return {
            "year": draft_year,
            "total_picks": len(picks),
            "picks": picks,
        }

