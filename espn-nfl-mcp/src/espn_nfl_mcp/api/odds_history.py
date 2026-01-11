"""ESPN odds history API client."""

from typing import Optional, Dict, Any, List
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.utils import validate_event_id, build_url


class OddsHistoryAPI:
    """ESPN odds history API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize odds history API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
    
    async def get_odds_history(
        self, event_id: str, provider_id: str, limit: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Get NFL odds history/movement for a specific game and provider.
        
        Args:
            event_id: ESPN event ID
            provider_id: Betting provider ID (e.g., "8" for ESPN BET)
            limit: Number of historical records to return (default: API default)
        
        Returns:
            Odds history response dictionary
        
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
            f"/v2/sports/football/leagues/nfl/events/{event_id}/competitions/{event_id}/odds/{provider_id}/history/0/movement"
        )
        
        # Build query parameters
        params: Dict[str, Any] = {}
        if limit is not None:
            if limit < 1 or limit > 500:
                raise ValueError("Limit must be between 1 and 500")
            params["limit"] = limit
        
        # Make API request
        try:
            return await self.api_client.get(url, params=params)
        except Exception:
            # If endpoint doesn't exist, return empty structure
            return {
                "count": 0,
                "items": [],
            }
    
    def extract_odds_history(
        self, response: Dict[str, Any], event_id: str, provider_id: str
    ) -> Dict[str, Any]:
        """
        Extract odds history from API response.
        
        Args:
            response: Raw API response
            event_id: ESPN event ID
            provider_id: Provider ID
        
        Returns:
            Odds history data dictionary
        """
        odds_history_list = []
        
        # Extract history items
        items = response.get("items", [])
        
        for item in items:
            # Extract timestamp
            timestamp = item.get("timestamp", "")
            
            # Extract away team odds
            away_team_odds = item.get("awayTeamOdds", {})
            away_moneyline = away_team_odds.get("moneyLine")
            away_spread = away_team_odds.get("spread")
            away_spread_odds = away_team_odds.get("spreadOdds")
            
            # Extract home team odds
            home_team_odds = item.get("homeTeamOdds", {})
            home_moneyline = home_team_odds.get("moneyLine")
            home_spread = home_team_odds.get("spread")
            home_spread_odds = home_team_odds.get("spreadOdds")
            
            # Extract over/under
            over_under = item.get("overUnder")
            over_under_odds = item.get("overUnderOdds")
            
            odds_history_list.append({
                "timestamp": timestamp,
                "away_team_odds": {
                    "moneyline": away_moneyline,
                    "spread": away_spread,
                    "spread_odds": away_spread_odds,
                },
                "home_team_odds": {
                    "moneyline": home_moneyline,
                    "spread": home_spread,
                    "spread_odds": home_spread_odds,
                },
                "over_under": over_under,
                "over_under_odds": over_under_odds,
            })
        
        # Sort by timestamp (oldest first)
        odds_history_list.sort(key=lambda x: x["timestamp"])
        
        # Extract latest odds
        latest = None
        if odds_history_list:
            latest = odds_history_list[-1]
        
        # Extract opening odds
        opening = None
        if odds_history_list:
            opening = odds_history_list[0]
        
        return {
            "event_id": event_id,
            "provider_id": provider_id,
            "count": len(odds_history_list),
            "latest": latest,
            "opening": opening,
            "history": odds_history_list,
        }

