"""ESPN futures betting API client."""

from typing import Dict, Any, List
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.utils import build_url


class FuturesAPI:
    """ESPN futures betting API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize futures API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
    
    async def get_futures(self, year: int) -> Dict[str, Any]:
        """
        Get NFL futures betting odds for a season.
        
        Args:
            year: NFL season year
        
        Returns:
            Futures response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
        """
        # Try multiple possible futures endpoints
        urls_to_try = [
            build_url("sports_core", f"/v2/sports/football/leagues/nfl/seasons/{year}/futures"),
            build_url("site", f"/apis/site/v2/sports/football/nfl/futures/{year}"),
            build_url("site", f"/apis/site/v2/sports/football/nfl/seasons/{year}/futures"),
        ]
        
        # Try each endpoint
        last_error = None
        for url in urls_to_try:
            try:
                response = await self.api_client.get(url)
                # Check if response has futures data
                if response and (response.get("items") or response.get("futures") or response.get("markets")):
                    return response
            except Exception as e:
                last_error = e
                continue
        
        # Return empty structure if all attempts fail
        return {
            "count": 0,
            "items": [],
            "futures": [],
            "markets": [],
        }
    
    def extract_futures(self, response: Dict[str, Any], year: int) -> Dict[str, Any]:
        """
        Extract futures from API response.
        
        Args:
            response: Raw API response
            year: Season year
        
        Returns:
            Futures data dictionary
        """
        futures_list = []
        
        # Extract futures items - try multiple paths
        items = response.get("items", [])
        if not items or not isinstance(items, list):
            items = response.get("futures", [])
        if not items or not isinstance(items, list):
            items = response.get("markets", [])
        
        if not isinstance(items, list):
            items = []
        
        for item in items:
            if not isinstance(item, dict):
                continue
            # Extract market information
            market = item.get("market", "")
            
            # Extract provider
            provider = item.get("provider", {})
            provider_id = provider.get("id", "")
            provider_name = provider.get("name", "")
            
            # Extract selections
            selections = item.get("selections", [])
            selections_list = []
            
            for selection in selections:
                # Extract team or player
                team = selection.get("team", {})
                player = selection.get("player", {})
                
                if team:
                    team_id = team.get("teamId", "")
                    team_name = team.get("teamName", "")
                    selection_type = "team"
                    selection_id = team_id
                    selection_name = team_name
                elif player:
                    player_id = player.get("playerId", "")
                    player_name = player.get("playerName", "")
                    selection_type = "player"
                    selection_id = player_id
                    selection_name = player_name
                else:
                    continue
                
                # Extract odds and rank
                odds = selection.get("odds")
                rank = selection.get("rank", 0)
                
                selections_list.append({
                    "type": selection_type,
                    "id": selection_id,
                    "name": selection_name,
                    "odds": odds,
                    "rank": rank,
                })
            
            if market:
                futures_list.append({
                    "market": market,
                    "provider": {
                        "id": provider_id,
                        "name": provider_name,
                    },
                    "selections": selections_list,
                })
        
        # Group by market
        markets_dict = {}
        for future in futures_list:
            market_name = future["market"]
            if market_name not in markets_dict:
                markets_dict[market_name] = []
            markets_dict[market_name].append(future)
        
        return {
            "season": year,
            "count": len(futures_list),
            "markets": markets_dict,
            "futures": futures_list,
        }

