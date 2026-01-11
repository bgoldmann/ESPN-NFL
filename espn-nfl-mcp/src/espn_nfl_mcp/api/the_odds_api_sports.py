"""The Odds API sports list client."""

from typing import Dict, Any
from espn_nfl_mcp.api.the_odds_api_base import TheOddsAPIClient


class TheOddsAPISportsAPI:
    """The Odds API sports list client."""
    
    def __init__(self, api_client: TheOddsAPIClient):
        """
        Initialize sports API client.
        
        Args:
            api_client: The Odds API client instance
        """
        self.api_client = api_client
        self.endpoint = "/v4/sports/"
    
    async def get_sports(self) -> list[Dict[str, Any]]:
        """
        Get list of available sports.
        
        Returns:
            List of sports with keys, titles, and active status
        
        Raises:
            ESPNAPIError: If API request fails
        """
        response = await self.api_client.get(self.endpoint)
        
        # Response is a list of sports
        if isinstance(response, list):
            return response
        elif isinstance(response, dict) and "sports" in response:
            return response["sports"]
        else:
            return []
    
    def extract_sports(self, response: list[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Extract and organize sports data.
        
        Args:
            response: Raw API response (list of sports)
        
        Returns:
            Organized sports dictionary
        """
        sports_list = []
        
        for sport in response:
            if not isinstance(sport, dict):
                continue
            
            sports_list.append({
                "key": sport.get("key", ""),
                "group": sport.get("group", ""),
                "title": sport.get("title", ""),
                "description": sport.get("description", ""),
                "active": sport.get("active", False),
                "has_outrights": sport.get("has_outrights", False),
            })
        
        return {
            "count": len(sports_list),
            "sports": sports_list,
        }

