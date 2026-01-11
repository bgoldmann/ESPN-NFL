"""ESPN game summary composite MCP tool."""

import json
from typing import Any, Dict, Optional
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.game_summary import GameSummaryAPI
from espn_nfl_mcp.schemas.game_summary import GameSummaryResponse
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import validate_event_id


class GameSummaryTool:
    """ESPN game summary composite MCP tool."""
    
    def __init__(
        self, game_summary_api: GameSummaryAPI, cache_manager: CacheManager
    ):
        """
        Initialize game summary tool.
        
        Args:
            game_summary_api: Game summary API client instance
            cache_manager: Cache manager instance
        """
        self.game_summary_api = game_summary_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_game_summary",
            description="Get comprehensive NFL game summary aggregating data from multiple sources (scoreboard, summary, odds, weather, stats)",
            inputSchema={
                "type": "object",
                "properties": {
                    "event_id": {
                        "type": "string",
                        "description": "ESPN event ID for the game",
                    },
                    "include_odds": {
                        "type": "boolean",
                        "description": "Include betting odds in summary",
                        "default": True,
                    },
                    "include_weather": {
                        "type": "boolean",
                        "description": "Include weather data in summary",
                        "default": True,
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
        include_odds = arguments.get("include_odds", True)
        include_weather = arguments.get("include_weather", True)
        
        if not event_id:
            error_response = {"error": "event_id is required"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        if not validate_event_id(event_id):
            error_response = {"error": f"Invalid event_id format: {event_id}"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        # Build cache key
        cache_key_parts = ["game_summary", event_id]
        if include_odds:
            cache_key_parts.append("odds")
        if include_weather:
            cache_key_parts.append("weather")
        cache_key = ":".join(cache_key_parts)
        
        # Use completed cache (game summaries don't change much after game)
        cache_type = "completed"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get comprehensive game summary from API
            combined_response = await self.game_summary_api.get_game_summary(
                event_id, include_odds=include_odds, include_weather=include_weather
            )
            
            # Extract and combine game summary
            summary_data = self.game_summary_api.extract_game_summary(
                combined_response, event_id
            )
            
            # Validate response with Pydantic (partial validation - some fields may be None)
            try:
                game_summary_response = GameSummaryResponse(**summary_data)
                response_dict = game_summary_response.model_dump()
            except Exception:
                # If validation fails, return data as-is (some optional fields may be missing)
                response_dict = summary_data
            
            # Cache response
            self.cache_manager.set(cache_key, response_dict, cache_type=cache_type)
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            # Return error response
            error_response = {
                "error": str(e),
                "event_id": event_id,
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

