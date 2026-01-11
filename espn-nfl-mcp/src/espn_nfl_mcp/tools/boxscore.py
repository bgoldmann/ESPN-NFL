"""ESPN boxscore MCP tool."""

import json
from typing import Any, Dict
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.boxscore import BoxscoreAPI
from espn_nfl_mcp.schemas.boxscore import BoxscoreResponse
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import validate_event_id


class BoxscoreTool:
    """ESPN boxscore MCP tool."""
    
    def __init__(self, boxscore_api: BoxscoreAPI, cache_manager: CacheManager):
        """
        Initialize boxscore tool.
        
        Args:
            boxscore_api: Boxscore API client instance
            cache_manager: Cache manager instance
        """
        self.boxscore_api = boxscore_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_boxscore",
            description="Get detailed NFL player and team statistics for a game",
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
        cache_key = f"boxscore:{event_id}"
        
        # Use completed cache (boxscores are for completed games)
        cache_type = "completed"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get boxscore from API (extracted from summary)
            raw_response = await self.boxscore_api.get_boxscore(event_id)
            
            # Extract boxscore
            boxscore_data = self.boxscore_api.extract_boxscore(raw_response, event_id)
            
            # Validate response with Pydantic
            boxscore_response = BoxscoreResponse(**boxscore_data)
            
            # Convert to dict for JSON serialization
            response_dict = boxscore_response.model_dump()
            
            # Cache response
            self.cache_manager.set(cache_key, response_dict, cache_type=cache_type)
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            # Return error response
            error_response = {
                "error": str(e),
                "event_id": event_id,
                "teams": [],
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

