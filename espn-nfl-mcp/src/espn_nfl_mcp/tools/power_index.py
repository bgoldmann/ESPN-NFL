"""ESPN power index MCP tool."""

import json
from typing import Any, Dict
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.power_index import PowerIndexAPI
from espn_nfl_mcp.schemas.power_index import PowerIndexResponse
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import validate_event_id, validate_team_id


class PowerIndexTool:
    """ESPN power index MCP tool."""
    
    def __init__(
        self, power_index_api: PowerIndexAPI, cache_manager: CacheManager
    ):
        """
        Initialize power index tool.
        
        Args:
            power_index_api: Power index API client instance
            cache_manager: Cache manager instance
        """
        self.power_index_api = power_index_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_power_index",
            description="Get ESPN Football Power Index (FPI) rating for a team in a matchup. Note: FPI ratings may not be available for current season - returns null if unavailable. Use espn_team_stats for current season performance data.",
            inputSchema={
                "type": "object",
                "properties": {
                    "event_id": {
                        "type": "string",
                        "description": "ESPN event ID for the game",
                    },
                    "team_id": {
                        "type": "string",
                        "description": "ESPN team ID",
                    },
                },
                "required": ["event_id", "team_id"],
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
        team_id = arguments.get("team_id")
        
        if not event_id:
            error_response = {"error": "event_id is required"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        if not team_id:
            error_response = {"error": "team_id is required"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        if not validate_event_id(event_id):
            error_response = {"error": f"Invalid event_id format: {event_id}"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        if not validate_team_id(team_id):
            error_response = {"error": f"Invalid team_id format: {team_id}"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        # Build cache key
        cache_key = f"power_index:{event_id}:{team_id}"
        
        # Use static cache (ratings update weekly)
        cache_type = "static"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get power index from API
            raw_response = await self.power_index_api.get_power_index(
                event_id, team_id
            )
            
            # Extract power index
            power_index_data = self.power_index_api.extract_power_index(
                raw_response, event_id, team_id
            )
            
            # Validate response with Pydantic (partial validation - some fields may be None)
            try:
                power_index_response = PowerIndexResponse(**power_index_data)
                response_dict = power_index_response.model_dump()
            except Exception:
                # If validation fails, return data as-is
                response_dict = power_index_data
            
            # Cache response
            self.cache_manager.set(cache_key, response_dict, cache_type=cache_type)
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            # Return error response
            error_response = {
                "error": str(e),
                "event_id": event_id,
                "team_id": team_id,
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

