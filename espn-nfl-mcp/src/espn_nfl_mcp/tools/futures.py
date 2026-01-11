"""ESPN futures betting MCP tool."""

import json
from typing import Any, Dict
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.futures import FuturesAPI
from espn_nfl_mcp.schemas.futures import FuturesResponse
from espn_nfl_mcp.cache import CacheManager


class FuturesTool:
    """ESPN futures betting MCP tool."""
    
    def __init__(self, futures_api: FuturesAPI, cache_manager: CacheManager):
        """
        Initialize futures tool.
        
        Args:
            futures_api: Futures API client instance
            cache_manager: Cache manager instance
        """
        self.futures_api = futures_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_futures",
            description="Get NFL futures betting odds for a season (Super Bowl, MVP, division winners, etc.)",
            inputSchema={
                "type": "object",
                "properties": {
                    "year": {
                        "type": "integer",
                        "description": "NFL season year",
                        "default": 2025,
                    },
                },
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
        year = arguments.get("year", 2025)
        
        # Build cache key
        cache_key = f"futures:{year}"
        
        # Use static cache (futures odds change infrequently)
        cache_type = "static"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get futures from API
            raw_response = await self.futures_api.get_futures(year)
            
            # Extract futures
            futures_data = self.futures_api.extract_futures(raw_response, year)
            
            # Validate response with Pydantic
            futures_response = FuturesResponse(**futures_data)
            
            # Convert to dict for JSON serialization
            response_dict = futures_response.model_dump()
            
            # Cache response
            self.cache_manager.set(cache_key, response_dict, cache_type=cache_type)
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            # Return error response
            error_response = {
                "error": str(e),
                "year": year,
                "futures": [],
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

