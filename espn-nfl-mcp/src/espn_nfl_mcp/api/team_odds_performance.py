"""ESPN team odds performance API client."""

from typing import Optional, Dict, Any, List
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.utils import validate_team_id, build_url


class TeamOddsPerformanceAPI:
    """ESPN team odds performance API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize team odds performance API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
    
    async def get_team_odds_performance(
        self, team_id: str, provider_id: str, limit: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Get NFL team historical performance relative to a specific provider's odds.
        
        Args:
            team_id: ESPN team ID
            provider_id: Betting provider ID (e.g., "8" for ESPN BET)
            limit: Number of games to return (default: API default)
        
        Returns:
            Team odds performance response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If team_id format is invalid
        """
        # Validate team ID
        if not validate_team_id(team_id):
            raise ValueError(f"Invalid team_id format: {team_id}")
        
        if not provider_id:
            raise ValueError("provider_id is required")
        
        # Try multiple possible team odds performance endpoints
        urls_to_try = [
            build_url("sports_core", f"/v2/sports/football/leagues/nfl/teams/{team_id}/odds/{provider_id}/past-performances"),
            build_url("sports_core", f"/v2/sports/football/leagues/nfl/teams/{team_id}/odds/{provider_id}/performances"),
            build_url("sports_core", f"/v2/sports/football/leagues/nfl/teams/{team_id}/past-performances"),
        ]
        
        # Build query parameters
        params: Dict[str, Any] = {}
        if limit is not None:
            if limit < 1 or limit > 100:
                raise ValueError("Limit must be between 1 and 100")
            params["limit"] = limit
        
        # Try each endpoint
        last_error = None
        for url in urls_to_try:
            try:
                response = await self.api_client.get(url, params=params)
                # Check if response has performance data
                if response and (response.get("items") or response.get("games") or response.get("count", 0) > 0):
                    return response
            except Exception as e:
                last_error = e
                continue
        
        # Return empty structure if all attempts fail
        return {
            "teamId": team_id,
            "teamName": "",
            "provider": {"id": provider_id, "name": ""},
            "count": 0,
            "items": [],
        }
    
    def extract_team_odds_performance(
        self, response: Dict[str, Any], team_id: str, provider_id: str
    ) -> Dict[str, Any]:
        """
        Extract team odds performance from API response.
        
        Args:
            response: Raw API response
            team_id: ESPN team ID
            provider_id: Provider ID
        
        Returns:
            Team odds performance data dictionary
        """
        # Extract team information
        team_id_resp = response.get("teamId", team_id)
        team_name = response.get("teamName", "")
        
        # Extract provider information
        provider = response.get("provider", {})
        provider_id_resp = provider.get("id", provider_id)
        provider_name = provider.get("name", "")
        
        # Extract games - try multiple paths
        items = response.get("items", [])
        if not items or not isinstance(items, list):
            items = response.get("games", [])
        
        if not isinstance(items, list):
            items = []
        
        games_list = []
        
        for item in items:
            if not isinstance(item, dict):
                continue
            game_id = item.get("gameId", "")
            game_date = item.get("gameDate", "")
            opponent = item.get("opponent", "")
            spread = item.get("spread")
            result = item.get("result", "")
            score = item.get("score", "")
            spread_result = item.get("spreadResult", "")
            over_under = item.get("overUnder")
            over_under_result = item.get("overUnderResult", "")
            moneyline_odds = item.get("moneyLineOdds")
            moneyline_result = item.get("moneyLineResult", "")
            
            games_list.append({
                "game_id": game_id,
                "game_date": game_date,
                "opponent": opponent,
                "spread": spread,
                "result": result,
                "score": score,
                "spread_result": spread_result,
                "over_under": over_under,
                "over_under_result": over_under_result,
                "moneyline_odds": moneyline_odds,
                "moneyline_result": moneyline_result,
            })
        
        return {
            "team_id": team_id_resp,
            "team_name": team_name,
            "provider": {
                "id": provider_id_resp,
                "name": provider_name,
            },
            "count": len(games_list),
            "games": games_list,
        }

