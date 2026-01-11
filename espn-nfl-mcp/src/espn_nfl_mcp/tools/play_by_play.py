"""ESPN play-by-play MCP tool."""

import json
from typing import Any, Dict
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.play_by_play import PlayByPlayAPI
from espn_nfl_mcp.schemas.play_by_play import PlayByPlayResponse
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import validate_event_id


class PlayByPlayTool:
    """ESPN play-by-play MCP tool."""
    
    def __init__(
        self, play_by_play_api: PlayByPlayAPI, cache_manager: CacheManager
    ):
        """
        Initialize play-by-play tool.
        
        Args:
            play_by_play_api: Play-by-play API client instance
            cache_manager: Cache manager instance
        """
        self.play_by_play_api = play_by_play_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_play_by_play",
            description="Get NFL play-by-play data for a game with drives and plays",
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
        cache_key = f"play_by_play:{event_id}"
        
        # Use completed cache (play-by-play doesn't change after game)
        cache_type = "completed"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get play-by-play from API
            raw_response = await self.play_by_play_api.get_play_by_play(event_id)
            
            # Extract play-by-play
            play_by_play_data = self.play_by_play_api.extract_play_by_play(
                raw_response, event_id
            )
            
            # Validate response with Pydantic
            play_by_play_response = PlayByPlayResponse(**play_by_play_data)
            
            # Convert to dict for JSON serialization
            response_dict = play_by_play_response.model_dump()
            
            # Cache response
            self.cache_manager.set(cache_key, response_dict, cache_type=cache_type)
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            # Return error response
            error_response = {
                "error": str(e),
                "event_id": event_id,
                "plays": [],
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

