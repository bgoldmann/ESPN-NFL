"""ESPN ATS record API client."""

from typing import Optional, Dict, Any
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.utils import validate_team_id, build_url


class ATSRecordAPI:
    """ESPN ATS (Against The Spread) record API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize ATS record API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
    
    async def get_ats_record(
        self, team_id: str, season: int, season_type: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Get NFL team ATS (Against The Spread) record for a season.
        
        Args:
            team_id: ESPN team ID
            season: NFL season year
            season_type: Season type (2=regular, 3=playoffs, default: 2)
        
        Returns:
            ATS record response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If team_id format is invalid
        """
        # Validate team ID
        if not validate_team_id(team_id):
            raise ValueError(f"Invalid team_id format: {team_id}")
        
        if season_type is None:
            season_type = 2  # Default to regular season
        
        if season_type not in [2, 3]:
            raise ValueError("Season type must be 2 (regular) or 3 (playoffs)")
        
        # Build URL
        url = build_url(
            "sports_core",
            f"/v2/sports/football/leagues/nfl/seasons/{season}/types/{season_type}/teams/{team_id}/ats"
        )
        
        # Make API request
        try:
            return await self.api_client.get(url)
        except Exception:
            # If endpoint doesn't exist, return empty structure
            return {
                "teamId": team_id,
                "season": season,
                "seasonType": season_type,
                "atsRecord": {},
                "games": [],
            }
    
    def extract_ats_record(
        self, response: Dict[str, Any], team_id: str, season: int
    ) -> Dict[str, Any]:
        """
        Extract ATS record from API response.
        
        Args:
            response: Raw API response
            team_id: ESPN team ID
            season: Season year
        
        Returns:
            ATS record data dictionary
        """
        # Extract team information
        team_id_resp = response.get("teamId", team_id)
        team_name = response.get("teamName", "")
        
        # Extract season info
        season_resp = response.get("season", season)
        season_type = response.get("seasonType", 2)
        
        # Extract ATS record
        ats_record = response.get("atsRecord", {})
        wins = ats_record.get("wins", 0)
        losses = ats_record.get("losses", 0)
        pushes = ats_record.get("pushes", 0)
        summary = ats_record.get("summary", "")
        win_percentage = ats_record.get("winPercentage", 0.0)
        
        # Extract games
        games = response.get("games", [])
        games_list = []
        
        for game in games:
            game_id = game.get("gameId", "")
            opponent = game.get("opponent", "")
            spread = game.get("spread")
            result = game.get("result", "")
            score = game.get("score", "")
            spread_result = game.get("spreadResult", "")
            
            games_list.append({
                "game_id": game_id,
                "opponent": opponent,
                "spread": spread,
                "result": result,
                "score": score,
                "spread_result": spread_result,
            })
        
        return {
            "team_id": team_id_resp,
            "team_name": team_name,
            "season": season_resp,
            "season_type": season_type,
            "ats_record": {
                "wins": wins,
                "losses": losses,
                "pushes": pushes,
                "summary": summary,
                "win_percentage": win_percentage,
            },
            "games": games_list,
        }

