"""ESPN venue API client."""

from typing import Optional, Dict, Any
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.api.team import TeamAPI
from espn_nfl_mcp.utils import validate_team_id, build_url


class VenueAPI:
    """ESPN venue API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize venue API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
        self.team_api = TeamAPI(api_client)  # Venue is often in team data
    
    async def get_venue(
        self, venue_id: Optional[str] = None, team_id: Optional[str] = None, event_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Get NFL venue/stadium information.
        
        Args:
            venue_id: ESPN venue ID (optional)
            team_id: ESPN team ID (optional, extracts venue from team data)
            event_id: ESPN event ID (optional, extracts venue from event data)
        
        Returns:
            Venue response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If team_id format is invalid
        """
        # If event_id provided, get venue from event/summary data (most reliable)
        if event_id:
            try:
                from espn_nfl_mcp.api.summary import SummaryAPI
                summary_api = SummaryAPI(self.api_client)
                summary_response = await summary_api.get_summary(event_id)
                # Venue is in header.competitions[0].venue
                header = summary_response.get("header", {})
                competitions = header.get("competitions", [])
                if competitions:
                    competition = competitions[0]
                    venue_data = competition.get("venue", {})
                    if venue_data:
                        return {"venue": venue_data}
            except Exception:
                pass
        
        # If team_id provided, try getting venue from team data or team's games
        if team_id:
            if not validate_team_id(team_id):
                raise ValueError(f"Invalid team_id format: {team_id}")
            try:
                team_response = await self.team_api.get_team(team_id)
                # Venue might be in team data or we need to get from a game
                if team_response:
                    team_data = team_response.get("team", {})
                    if isinstance(team_data, dict):
                        venue_data = team_data.get("venue", {})
                        if venue_data:
                            return {"venue": venue_data, "team": team_data}
                    # If no venue in team data, try getting from team's next game
                    # For now, return team response for extraction
                    return team_response
            except Exception:
                pass
        
        # If venue_id provided, try direct venue endpoints
        if venue_id:
            urls_to_try = [
                build_url("site", f"/apis/site/v2/sports/football/nfl/venues/{venue_id}"),
                build_url("sports_core", f"/v2/sports/football/leagues/nfl/venues/{venue_id}"),
            ]
            
            for url in urls_to_try:
                try:
                    response = await self.api_client.get(url)
                    if response and response.get("venue"):
                        return response
                except Exception:
                    continue
        
        # Fallback: Try getting venue from scoreboard/schedule if we have event_id
        # For now, return empty structure
        if venue_id:
            return {"venue": {"id": venue_id}}
        elif team_id:
            return {"team": {"id": team_id}, "venue": {}}
        
        # Neither provided - return error structure
        return {"error": "Either venue_id or team_id must be provided"}
    
    def extract_venue(
        self, response: Dict[str, Any], venue_id: Optional[str] = None, team_id: Optional[str] = None, event_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Extract venue from API response.
        
        Args:
            response: Raw API response
            venue_id: ESPN venue ID (optional)
            team_id: ESPN team ID (optional)
            event_id: ESPN event ID (optional)
        
        Returns:
            Venue data dictionary
        """
        # Extract venue from response - try multiple paths
        venue = response.get("venue", {})
        
        # Try header.competitions[0].venue path (from event/summary - most reliable)
        if (not venue or not isinstance(venue, dict)) and "header" in response:
            header = response.get("header", {})
            if isinstance(header, dict):
                competitions = header.get("competitions", [])
                if competitions and isinstance(competitions[0], dict):
                    venue = competitions[0].get("venue", {})
        
        # Try nested in team data
        if (not venue or not isinstance(venue, dict)) and team_id:
            team = response.get("team", {})
            if isinstance(team, dict):
                venue = team.get("venue", {})
        
        # Try at root level if structured differently
        if not venue or not isinstance(venue, dict):
            # Check if response itself is venue data
            if response.get("id") and (response.get("fullName") or response.get("name")):
                venue = response
        
        if not venue or not isinstance(venue, dict):
            return {
                "venue_id": venue_id or "",
                "full_name": "",
                "city": "",
                "state": "",
                "zip_code": "",
                "country": "USA",
                "capacity": None,
                "surface_type": "",
                "roof_type": "open",
                "indoor": None,
                "dome": None,
                "latitude": None,
                "longitude": None,
                "error": "Venue information not available. Try providing event_id instead of team_id for more reliable results.",
            }
        
        # Extract venue information
        venue_id_resp = venue.get("id", venue_id or "")
        full_name = venue.get("fullName", "")
        
        # Extract address
        address = venue.get("address", {})
        city = address.get("city", "")
        state = address.get("state", "")
        zip_code = address.get("zipCode", "")
        country = address.get("country", "USA")
        
        # Extract capacity
        capacity = venue.get("capacity")
        
        # Extract surface
        surface = venue.get("grass", {})
        surface_type = surface.get("type", "") if isinstance(surface, dict) else None
        if not surface_type:
            surface_type = venue.get("surface", "")
        
        # Extract roof type
        indoor = venue.get("indoor", False)
        dome = venue.get("dome", False)
        roof_type = "dome" if dome else ("indoor" if indoor else "open")
        
        # Extract coordinates if available
        coordinates = venue.get("coordinates", {})
        latitude = coordinates.get("latitude") if isinstance(coordinates, dict) else None
        longitude = coordinates.get("longitude") if isinstance(coordinates, dict) else None
        
        return {
            "venue_id": venue_id_resp or venue_id or "",
            "full_name": full_name or "",
            "city": city or "",
            "state": state or "",
            "zip_code": zip_code or "",
            "country": country or "USA",
            "capacity": capacity,
            "surface_type": surface_type or "",
            "roof_type": roof_type or "open",
            "indoor": indoor,
            "dome": dome,
            "latitude": latitude,
            "longitude": longitude,
        }

