"""ESPN odds MCP tool."""

import json
from typing import Any, Dict
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.odds import OddsAPI
from espn_nfl_mcp.schemas.odds import OddsResponse
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import validate_event_id


class OddsTool:
    """ESPN odds MCP tool."""
    
    def __init__(self, odds_api: OddsAPI, cache_manager: CacheManager):
        """
        Initialize odds tool.
        
        Args:
            odds_api: Odds API client instance
            cache_manager: Cache manager instance
        """
        self.odds_api = odds_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_event_odds",
            description="Get NFL betting odds (moneyline, spread, over/under) for a game from multiple providers",
            inputSchema={
                "type": "object",
                "properties": {
                    "event_id": {
                        "type": "string",
                        "description": "ESPN event ID for the game",
                    },
                    "provider_id": {
                        "type": "string",
                        "description": "Betting provider ID (optional, defaults to first available provider like ESPN BET)",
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
        provider_id = arguments.get("provider_id")
        
        if not event_id:
            error_response = {"error": "event_id is required"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        if not validate_event_id(event_id):
            error_response = {"error": f"Invalid event_id format: {event_id}"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        # Build cache key
        cache_key_parts = ["odds", event_id]
        if provider_id:
            cache_key_parts.append(provider_id)
        cache_key = ":".join(cache_key_parts)
        
        # Use live cache (odds change frequently during game day)
        cache_type = "live"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get odds from API
            raw_response = await self.odds_api.get_odds(event_id, provider_id=provider_id)
            
            # Extract odds
            odds_data = self.odds_api.extract_odds(raw_response, event_id)
            
            # Validate response with Pydantic
            odds_response = OddsResponse(**odds_data)
            
            # Convert to dict for JSON serialization
            response_dict = odds_response.model_dump()
            
            # Add decimal odds conversion for convenience
            away_moneyline = response_dict.get("away_team", {}).get("current", {}).get("moneyline")
            if away_moneyline is not None:
                response_dict.setdefault("away_team", {}).setdefault("current", {})["decimal_odds"] = OddsAPI.american_to_decimal(away_moneyline)
            
            home_moneyline = response_dict.get("home_team", {}).get("current", {}).get("moneyline")
            if home_moneyline is not None:
                response_dict.setdefault("home_team", {}).setdefault("current", {})["decimal_odds"] = OddsAPI.american_to_decimal(home_moneyline)
            
            # Cache response
            self.cache_manager.set(cache_key, response_dict, cache_type=cache_type)
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            # Return error response
            error_response = {
                "error": str(e),
                "event_id": event_id,
                "provider_id": provider_id,
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

