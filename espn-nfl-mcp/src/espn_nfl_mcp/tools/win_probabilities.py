"""ESPN win probabilities MCP tool."""

import json
from typing import Any, Dict, Optional
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.win_probabilities import WinProbabilitiesAPI
from espn_nfl_mcp.schemas.win_probabilities import WinProbabilitiesResponse
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import validate_event_id


class WinProbabilitiesTool:
    """ESPN win probabilities MCP tool."""
    
    def __init__(
        self, win_probabilities_api: WinProbabilitiesAPI, cache_manager: CacheManager
    ):
        """
        Initialize win probabilities tool.
        
        Args:
            win_probabilities_api: Win probabilities API client instance
            cache_manager: Cache manager instance
        """
        self.win_probabilities_api = win_probabilities_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_win_probabilities",
            description="Get NFL game win probabilities, updated live during games. Note: Only available during live games - returns empty for future games. Use espn_power_index for pre-game probabilities.",
            inputSchema={
                "type": "object",
                "properties": {
                    "event_id": {
                        "type": "string",
                        "description": "ESPN event ID for the game",
                    },
                    "limit": {
                        "type": "integer",
                        "description": "Number of probability records to return",
                        "default": 200,
                        "minimum": 1,
                        "maximum": 500,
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
        limit = arguments.get("limit", 200)
        
        if not event_id:
            error_response = {"error": "event_id is required"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        if not validate_event_id(event_id):
            error_response = {"error": f"Invalid event_id format: {event_id}"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        # Build cache key
        cache_key = f"win_probabilities:{event_id}:{limit}"
        
        # Use live cache (probabilities update during games)
        cache_type = "live"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get win probabilities from API
            raw_response = await self.win_probabilities_api.get_win_probabilities(
                event_id, limit=limit
            )
            
            # Extract win probabilities
            probabilities_data = self.win_probabilities_api.extract_win_probabilities(
                raw_response, event_id
            )
            
            # Validate response with Pydantic
            probabilities_response = WinProbabilitiesResponse(**probabilities_data)
            
            # Convert to dict for JSON serialization
            response_dict = probabilities_response.model_dump()
            
            # Cache response
            self.cache_manager.set(cache_key, response_dict, cache_type=cache_type)
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            # Return error response
            error_response = {
                "error": str(e),
                "event_id": event_id,
                "limit": limit,
                "probabilities": [],
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

