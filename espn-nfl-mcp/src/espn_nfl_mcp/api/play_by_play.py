"""ESPN play-by-play API client."""

from typing import Dict, Any
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.utils import validate_event_id, build_url


class PlayByPlayAPI:
    """ESPN play-by-play API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize play-by-play API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
    
    async def get_play_by_play(self, event_id: str) -> Dict[str, Any]:
        """
        Get NFL play-by-play data for a specific event.
        
        Args:
            event_id: ESPN event ID
        
        Returns:
            Play-by-play response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If event_id format is invalid
        """
        # Validate event ID
        if not validate_event_id(event_id):
            raise ValueError(f"Invalid event_id format: {event_id}")
        
        # Build URL (play-by-play is in summary endpoint from site.web.api.espn.com)
        url = build_url("site_web", f"/v2/sports/football/nfl/summary")
        
        # Make API request
        params = {"event": event_id}
        try:
            return await self.api_client.get(url, params=params)
        except Exception as e:
            # If resource not found (404) or other errors, return empty structure
            # Play-by-play may not be available for future games
            error_msg = str(e).lower()
            if "404" in error_msg or "not found" in error_msg or "resource" in error_msg:
                return {
                    "event_id": event_id,
                    "drives": {"previous": []},
                    "plays": [],
                    "message": "Play-by-play not available for this event",
                }
            raise
    
    def extract_play_by_play(
        self, response: Dict[str, Any], event_id: str
    ) -> Dict[str, Any]:
        """
        Extract play-by-play from API response.
        
        Args:
            response: Raw API response
            event_id: ESPN event ID
        
        Returns:
            Play-by-play data dictionary
        """
        # Extract drives and plays
        drives = response.get("drives", {}).get("previous", [])
        
        plays = []
        for drive in drives:
            drive_id = drive.get("id", "")
            drive_description = drive.get("description", "")
            drive_result = drive.get("result", {})
            
            # Extract plays in drive
            drive_plays = drive.get("plays", [])
            
            for play in drive_plays:
                play_id = play.get("id", "")
                play_text = play.get("text", "")
                play_type = play.get("type", {}).get("text", "")
                
                # Extract scoring play info
                scoring_play = play.get("scoringPlay", False)
                play_result = play.get("result", {})
                
                # Extract period/quarter
                period = play.get("period", {})
                period_number = period.get("number") if isinstance(period, dict) else period
                
                # Extract clock
                clock = play.get("clock", {})
                clock_display = clock.get("displayValue", "") if isinstance(clock, dict) else str(clock)
                
                # Extract yards
                start_yard_line = play.get("start", {}).get("yardLine") if isinstance(play.get("start"), dict) else None
                end_yard_line = play.get("end", {}).get("yardLine") if isinstance(play.get("end"), dict) else None
                
                plays.append({
                    "play_id": play_id,
                    "drive_id": drive_id,
                    "period": period_number,
                    "clock": clock_display,
                    "type": play_type,
                    "text": play_text,
                    "scoring_play": scoring_play,
                    "start_yard_line": start_yard_line,
                    "end_yard_line": end_yard_line,
                    "result": play_result,
                })
        
        return {
            "event_id": event_id,
            "total_plays": len(plays),
            "drives": len(drives),
            "plays": plays,
        }

