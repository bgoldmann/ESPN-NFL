"""ESPN predictor MCP tool."""

import json
from typing import Any, Dict
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.predictor import PredictorAPI
from espn_nfl_mcp.schemas.predictor import PredictorResponse
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import validate_event_id


class PredictorTool:
    """ESPN predictor MCP tool."""
    
    def __init__(self, predictor_api: PredictorAPI, cache_manager: CacheManager):
        """
        Initialize predictor tool.
        
        Args:
            predictor_api: Predictor API client instance
            cache_manager: Cache manager instance
        """
        self.predictor_api = predictor_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_predictor",
            description="Get ESPN's prediction metrics and analytics for a game (projected scores, win probabilities, key factors). Note: Predictions may not be available for future games - returns null if unavailable. Use espn_power_index, espn_team_stats, and espn_matchup_history as alternatives.",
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
        cache_key = f"predictor:{event_id}"
        
        # Use completed cache (predictions don't change much after game starts)
        cache_type = "completed"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get predictor from API
            raw_response = await self.predictor_api.get_predictor(event_id)
            
            # Extract predictor
            predictor_data = self.predictor_api.extract_predictor(raw_response, event_id)
            
            # Validate response with Pydantic (partial validation - some fields may be None)
            try:
                predictor_response = PredictorResponse(**predictor_data)
                response_dict = predictor_response.model_dump()
            except Exception:
                # If validation fails, return data as-is
                response_dict = predictor_data
            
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

