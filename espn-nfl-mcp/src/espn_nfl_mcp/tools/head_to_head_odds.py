"""ESPN head-to-head odds MCP tool."""

import json
from typing import Any, Dict
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.head_to_head_odds import HeadToHeadOddsAPI
from espn_nfl_mcp.schemas.head_to_head_odds import HeadToHeadOddsResponse
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import validate_event_id


class HeadToHeadOddsTool:
    """ESPN head-to-head odds MCP tool."""
    
    def __init__(
        self, head_to_head_odds_api: HeadToHeadOddsAPI, cache_manager: CacheManager
    ):
        """
        Initialize head-to-head odds tool.
        
        Args:
            head_to_head_odds_api: Head-to-head odds API client instance
            cache_manager: Cache manager instance
        """
        self.head_to_head_odds_api = head_to_head_odds_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_head_to_head_odds",
            description="Get NFL head-to-head betting lines (player props) for a game",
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
        cache_key = f"head_to_head_odds:{event_id}:{provider_id}"
        
        # Use live cache (props can change frequently)
        cache_type = "live"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get head-to-head odds from API
            raw_response = await self.head_to_head_odds_api.get_head_to_head_odds(
                event_id, provider_id
            )
            
            # Extract head-to-head odds
            props_data = self.head_to_head_odds_api.extract_head_to_head_odds(
                raw_response, event_id, provider_id
            )
            
            # Validate response with Pydantic
            props_response = HeadToHeadOddsResponse(**props_data)
            
            # Convert to dict for JSON serialization
            response_dict = props_response.model_dump()
            
            # Cache response
            self.cache_manager.set(cache_key, response_dict, cache_type=cache_type)
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            # Return error response
            error_response = {
                "error": str(e),
                "event_id": event_id,
                "provider_id": provider_id,
                "props": [],
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

