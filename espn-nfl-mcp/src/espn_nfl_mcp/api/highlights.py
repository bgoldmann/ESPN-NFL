"""ESPN highlights API client."""

from typing import Dict, Any, List
from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.utils import validate_event_id, build_url


class HighlightsAPI:
    """ESPN highlights API client."""
    
    def __init__(self, api_client: ESPNAPIClient):
        """
        Initialize highlights API client.
        
        Args:
            api_client: ESPN API client instance
        """
        self.api_client = api_client
    
    async def get_highlights(self, event_id: str) -> Dict[str, Any]:
        """
        Get NFL game highlights for a specific event.
        
        Args:
            event_id: ESPN event ID
        
        Returns:
            Highlights response dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ValueError: If event_id format is invalid
        """
        # Validate event ID
        if not validate_event_id(event_id):
            raise ValueError(f"Invalid event_id format: {event_id}")
        
        # Build URL
        url = build_url(
            "site", f"/apis/site/v2/sports/football/nfl/events/{event_id}/videos"
        )
        
        # Make API request
        try:
            return await self.api_client.get(url)
        except Exception as e:
            # If 500 error or other server errors, return empty structure
            # Highlights may not be available for future games or may cause server errors
            error_msg = str(e).lower()
            if "500" in error_msg or "server error" in error_msg or "internal" in error_msg:
                return {
                    "event_id": event_id,
                    "videos": [],
                    "items": [],
                    "data": [],
                    "message": "Highlights not available for this event",
                }
            raise
    
    def extract_highlights(
        self, response: Dict[str, Any], event_id: str
    ) -> Dict[str, Any]:
        """
        Extract highlights from API response.
        
        Args:
            response: Raw API response
            event_id: ESPN event ID
        
        Returns:
            Highlights data dictionary
        """
        highlights_list = []
        
        # Extract highlights from response
        # Structure may vary - try multiple paths
        items = response.get("videos", response.get("items", response.get("data", [])))
        
        for item in items:
            # Extract video information
            video_id = item.get("id", item.get("videoId", ""))
            title = item.get("headline", item.get("title", ""))
            description = item.get("description", "")
            
            # Extract thumbnail
            images = item.get("images", [])
            thumbnail_url = None
            if images:
                thumbnail_url = images[0].get("url")
            
            # Extract video URL
            links = item.get("links", {})
            video_url = None
            
            # Try different link structures
            if isinstance(links, dict):
                video_link = links.get("video", links.get("source", {}))
                if isinstance(video_link, dict):
                    video_url = video_link.get("href", video_link.get("url"))
                elif isinstance(video_link, str):
                    video_url = video_link
            
            # Extract duration
            duration = item.get("duration", "")
            
            # Extract published date
            published = item.get("published", item.get("publishedDate", ""))
            
            highlights_list.append({
                "video_id": video_id,
                "title": title,
                "description": description,
                "thumbnail_url": thumbnail_url,
                "video_url": video_url,
                "duration": duration,
                "published": published,
            })
        
        return {
            "event_id": event_id,
            "count": len(highlights_list),
            "highlights": highlights_list,
        }

