"""ESPN odds history MCP tool."""

import json
from typing import Any, Dict, Optional
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.odds_history import OddsHistoryAPI
from espn_nfl_mcp.schemas.odds_history import OddsHistoryResponse
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import validate_event_id


class OddsHistoryTool:
    """ESPN odds history MCP tool."""
    
    def __init__(
        self, odds_history_api: OddsHistoryAPI, cache_manager: CacheManager
    ):
        """
        Initialize odds history tool.
        
        Args:
            odds_history_api: Odds history API client instance
            cache_manager: Cache manager instance
        """
        self.odds_history_api = odds_history_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_odds_history",
            description="Get historical odds movement for a specific NFL game and betting provider. Note: Historical data may be limited - use odds_get_historical_odds (The Odds API) for comprehensive historical data.",
            inputSchema={
                "type": "object",
                "properties": {
                    "event_id": {
                        "type": "string",
                        "description": "ESPN event ID for the game",
                    },
                    "provider_id": {
                        "type": "string",
                        "description": "Betting provider ID (e.g., '8' for ESPN BET)",
                    },
                    "limit": {
                        "type": "integer",
                        "description": "Number of historical records to return",
                        "minimum": 1,
                        "maximum": 500,
                    },
                },
                "required": ["event_id", "provider_id"],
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
        provider_id = arguments.get("provider_id")
        limit = arguments.get("limit")
        
        if not event_id:
            error_response = {"error": "event_id is required"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        if not provider_id:
            error_response = {"error": "provider_id is required"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        if not validate_event_id(event_id):
            error_response = {"error": f"Invalid event_id format: {event_id}"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        # Build cache key
        cache_key_parts = ["odds_history", event_id, provider_id]
        if limit:
            cache_key_parts.append(str(limit))
        cache_key = ":".join(cache_key_parts)
        
        # Use completed cache (historical data doesn't change)
        cache_type = "completed"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get odds history from API
            raw_response = await self.odds_history_api.get_odds_history(
                event_id, provider_id, limit=limit
            )
            
            # Extract odds history
            history_data = self.odds_history_api.extract_odds_history(
                raw_response, event_id, provider_id
            )
            
            # Validate response with Pydantic
            history_response = OddsHistoryResponse(**history_data)
            
            # Convert to dict for JSON serialization
            response_dict = history_response.model_dump()
            
            # Cache response
            self.cache_manager.set(cache_key, response_dict, cache_type=cache_type)
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            # Return error response
            error_response = {
                "error": str(e),
                "event_id": event_id,
                "provider_id": provider_id,
                "limit": limit,
                "history": [],
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

