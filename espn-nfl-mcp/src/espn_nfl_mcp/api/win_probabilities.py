"""ESPN win probabilities API client."""

from typing import Optional, Dict, Any, List
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.utils import validate_event_id, build_url


class WinProbabilitiesAPI:
    """ESPN win probabilities API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize win probabilities API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
    
    async def get_win_probabilities(
        self, event_id: str, limit: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Get NFL game win probabilities.
        
        Args:
            event_id: ESPN event ID
            limit: Number of probability records to return (default: 200)
        
        Returns:
            Win probabilities response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If event_id format is invalid
        """
        # Validate event ID
        if not validate_event_id(event_id):
            raise ValueError(f"Invalid event_id format: {event_id}")
        
        # Build URL
        url = build_url(
            "sports_core",
            f"/v2/sports/football/leagues/nfl/events/{event_id}/competitions/{event_id}/probabilities"
        )
        
        # Build query parameters
        params: Dict[str, Any] = {}
        if limit is not None:
            if limit < 1 or limit > 500:
                raise ValueError("Limit must be between 1 and 500")
            params["limit"] = limit
        else:
            params["limit"] = 200  # Default limit
        
        # Make API request
        try:
            return await self.api_client.get(url, params=params)
        except Exception as e:
            # If 400 error or other client errors, return empty structure
            # Win probabilities may not be available for future games
            error_msg = str(e).lower()
            if "400" in error_msg or "bad request" in error_msg:
                return {
                    "event_id": event_id,
                    "items": [],
                    "message": "Win probabilities not available for this event",
                }
            raise
    
    def extract_win_probabilities(
        self, response: Dict[str, Any], event_id: str
    ) -> Dict[str, Any]:
        """
        Extract win probabilities from API response.
        
        Args:
            response: Raw API response
            event_id: ESPN event ID
        
        Returns:
            Win probabilities data dictionary
        """
        probabilities_list = []
        
        # Extract probabilities from response
        items = response.get("items", [])
        
        for item in items:
            # Extract timestamp
            timestamp = item.get("timestamp", "")
            
            # Extract away team data
            away_team = item.get("awayTeam", {})
            away_team_id = away_team.get("teamId", "")
            away_win_probability = away_team.get("winProbability", 0.0)
            away_score = away_team.get("score", 0)
            
            # Extract home team data
            home_team = item.get("homeTeam", {})
            home_team_id = home_team.get("teamId", "")
            home_win_probability = home_team.get("winProbability", 0.0)
            home_score = home_team.get("score", 0)
            
            # Extract play ID if available
            play_id = item.get("playId")
            
            probabilities_list.append({
                "timestamp": timestamp,
                "away_team_id": away_team_id,
                "away_win_probability": away_win_probability,
                "away_score": away_score,
                "home_team_id": home_team_id,
                "home_win_probability": home_win_probability,
                "home_score": home_score,
                "play_id": play_id,
            })
        
        # Sort by timestamp (oldest first)
        probabilities_list.sort(key=lambda x: x["timestamp"])
        
        # Extract latest probabilities
        latest = None
        if probabilities_list:
            latest = probabilities_list[-1]
        
        return {
            "event_id": event_id,
            "count": len(probabilities_list),
            "latest": latest,
            "probabilities": probabilities_list,
        }

