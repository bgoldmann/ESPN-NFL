"""ESPN venue MCP tool."""

import json
from typing import Any, Dict, Optional
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.venue import VenueAPI
from espn_nfl_mcp.schemas.venue import VenueResponse
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import validate_team_id


class VenueTool:
    """ESPN venue MCP tool."""
    
    def __init__(self, venue_api: VenueAPI, cache_manager: CacheManager):
        """
        Initialize venue tool.
        
        Args:
            venue_api: Venue API client instance
            cache_manager: Cache manager instance
        """
        self.venue_api = venue_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_venue",
            description="Get NFL stadium/venue information",
            inputSchema={
                "type": "object",
                "properties": {
                    "venue_id": {
                        "type": "string",
                        "description": "ESPN venue ID (optional, if not provided can extract from team info)",
                    },
                    "team_id": {
                        "type": "string",
                        "description": "Get venue for a specific team (alternative to venue_id)",
                    },
                    "event_id": {
                        "type": "string",
                        "description": "ESPN event ID (optional, extracts venue from event/game data - most reliable)",
                    },
                },
            },
        )
    
    async def handle(self, arguments: Dict[str, Any]) -> list[TextContent]:
        """
        Handle tool call.
        
        Args:
            arguments: Tool arguments
        
        Returns:
            Tool response content
        """
        # Extract parameters
        venue_id = arguments.get("venue_id")
        team_id = arguments.get("team_id")
        event_id = arguments.get("event_id")
        
        # At least one must be provided
        if not venue_id and not team_id and not event_id:
            error_response = {
                "error": "Either venue_id, team_id, or event_id must be provided"
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        # Validate team_id if provided
        if team_id and not validate_team_id(team_id):
            error_response = {"error": f"Invalid team_id format: {team_id}"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        # Build cache key
        cache_key_parts = ["venue"]
        if venue_id:
            cache_key_parts.append(venue_id)
        if team_id:
            cache_key_parts.append(f"team_{team_id}")
        if event_id:
            cache_key_parts.append(f"event_{event_id}")
        cache_key = ":".join(cache_key_parts)
        
        # Use static cache (venue info rarely changes)
        cache_type = "static"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get venue from API
            raw_response = await self.venue_api.get_venue(
                venue_id=venue_id, team_id=team_id, event_id=event_id
            )
            
            # Extract venue
            venue_data = self.venue_api.extract_venue(
                raw_response, venue_id=venue_id, team_id=team_id, event_id=event_id
            )
            
            # Validate response with Pydantic
            venue_response = VenueResponse(**venue_data)
            
            # Convert to dict for JSON serialization
            response_dict = venue_response.model_dump()
            
            # Cache response
            self.cache_manager.set(cache_key, response_dict, cache_type=cache_type)
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            # Return error response
            error_response = {
                "error": str(e),
                "venue_id": venue_id,
                "team_id": team_id,
                "event_id": event_id,
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

