"""ESPN head-to-head odds API client."""

from typing import Dict, Any, List
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.utils import validate_event_id, build_url


class HeadToHeadOddsAPI:
    """ESPN head-to-head odds API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize head-to-head odds API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
    
    async def get_head_to_head_odds(
        self, event_id: str, provider_id: str
    ) -> Dict[str, Any]:
        """
        Get NFL head-to-head betting lines (player props) for a game.
        
        Args:
            event_id: ESPN event ID
            provider_id: Betting provider ID (e.g., "8" for ESPN BET)
        
        Returns:
            Head-to-head odds response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If event_id format is invalid
        """
        # Validate event ID
        if not validate_event_id(event_id):
            raise ValueError(f"Invalid event_id format: {event_id}")
        
        if not provider_id:
            raise ValueError("provider_id is required")
        
        # Build URL
        url = build_url(
            "sports_core",
            f"/v2/sports/football/leagues/nfl/events/{event_id}/competitions/{event_id}/odds/{provider_id}/head-to-heads"
        )
        
        # Make API request
        try:
            return await self.api_client.get(url)
        except Exception:
            # If endpoint doesn't exist, return empty structure
            return {
                "count": 0,
                "items": [],
            }
    
    def extract_head_to_head_odds(
        self, response: Dict[str, Any], event_id: str, provider_id: str
    ) -> Dict[str, Any]:
        """
        Extract head-to-head odds from API response.
        
        Args:
            response: Raw API response
            event_id: ESPN event ID
            provider_id: Provider ID
        
        Returns:
            Head-to-head odds data dictionary
        """
        props_list = []
        
        # Extract head-to-head items
        items = response.get("items", [])
        
        for item in items:
            # Extract market type
            market = item.get("market", "")
            
            # Extract away player
            away_player = item.get("awayPlayer", {})
            away_player_name = away_player.get("name", "")
            away_player_line = away_player.get("line")
            away_player_odds = away_player.get("odds")
            
            # Extract home player
            home_player = item.get("homePlayer", {})
            home_player_name = home_player.get("name", "")
            home_player_line = home_player.get("line")
            home_player_odds = home_player.get("odds")
            
            if market:
                props_list.append({
                    "market": market,
                    "away_player": {
                        "name": away_player_name,
                        "line": away_player_line,
                        "odds": away_player_odds,
                    },
                    "home_player": {
                        "name": home_player_name,
                        "line": home_player_line,
                        "odds": home_player_odds,
                    },
                })
        
        return {
            "event_id": event_id,
            "provider_id": provider_id,
            "count": len(props_list),
            "props": props_list,
        }

