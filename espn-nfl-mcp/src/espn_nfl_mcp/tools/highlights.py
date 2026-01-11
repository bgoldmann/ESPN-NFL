"""ESPN highlights MCP tool."""

import json
from typing import Any, Dict
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.highlights import HighlightsAPI
from espn_nfl_mcp.schemas.highlights import HighlightsResponse
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import validate_event_id


class HighlightsTool:
    """ESPN highlights MCP tool."""
    
    def __init__(
        self, highlights_api: HighlightsAPI, cache_manager: CacheManager
    ):
        """
        Initialize highlights tool.
        
        Args:
            highlights_api: Highlights API client instance
            cache_manager: Cache manager instance
        """
        self.highlights_api = highlights_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_highlights",
            description="Get NFL game video highlights for a specific game",
            inputSchema={
                "type": "object",
                "properties": {
                    "event_id": {
                        "type": "string",
                        "description": "ESPN event ID for the game",
                    },
                },
                "required": ["event_id"],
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
        event_id = arguments.get("event_id")
        
        if not event_id:
            error_response = {"error": "event_id is required"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        if not validate_event_id(event_id):
            error_response = {"error": f"Invalid event_id format: {event_id}"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        # Build cache key
        cache_key = f"highlights:{event_id}"
        
        # Use completed cache (highlights don't change after game)
        cache_type = "completed"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get highlights from API
            raw_response = await self.highlights_api.get_highlights(event_id)
            
            # Extract highlights
            highlights_data = self.highlights_api.extract_highlights(
                raw_response, event_id
            )
            
            # Validate response with Pydantic
            highlights_response = HighlightsResponse(**highlights_data)
            
            # Convert to dict for JSON serialization
            response_dict = highlights_response.model_dump()
            
            # Cache response
            self.cache_manager.set(cache_key, response_dict, cache_type=cache_type)
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            # Return error response
            error_response = {
                "error": str(e),
                "event_id": event_id,
                "highlights": [],
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

