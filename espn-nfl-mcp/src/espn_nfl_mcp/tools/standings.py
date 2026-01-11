"""ESPN standings MCP tool."""

import json
from typing import Any, Dict
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.standings import StandingsAPI
from espn_nfl_mcp.schemas.standings import StandingsResponse
from espn_nfl_mcp.cache import CacheManager


class StandingsTool:
    """ESPN standings MCP tool."""
    
    def __init__(self, standings_api: StandingsAPI, cache_manager: CacheManager):
        """
        Initialize standings tool.
        
        Args:
            standings_api: Standings API client instance
            cache_manager: Cache manager instance
        """
        self.standings_api = standings_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_standings",
            description="Get NFL league standings by conference and division",
            inputSchema={
                "type": "object",
                "properties": {
                    "season": {
                        "type": "integer",
                        "description": "NFL season year",
                        "default": 2025,
                    },
                    "season_type": {
                        "type": "integer",
                        "description": "Season type: 2=regular, 3=playoffs",
                        "enum": [2, 3],
                        "default": 2,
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
        # Extract parameters with defaults
        # Default to current year (2025 for testing, but should be dynamic)
        from datetime import datetime
        current_year = datetime.now().year
        season = arguments.get("season")
        if season is None:
            # Default to current year, but if we're in offseason, use previous year
            season = current_year
        season_type = arguments.get("season_type", 2)
        
        # Build cache key
        cache_key = f"standings:{season}:{season_type}"
        
        # Use static cache (standings change infrequently)
        cache_type = "static"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get standings from API
            raw_response = await self.standings_api.get_standings(
                season=season, season_type=season_type
            )
            
            # Extract standings
            standings_data = self.standings_api.extract_standings(raw_response)
            
            # Validate response with Pydantic
            standings_response = StandingsResponse(**standings_data)
            
            # Convert to dict for JSON serialization
            response_dict = standings_response.model_dump()
            
            # Cache response
            self.cache_manager.set(cache_key, response_dict, cache_type=cache_type)
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            # Return error response
            error_response = {
                "error": str(e),
                "season": season,
                "season_type": season_type,
                "conferences": {},
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

