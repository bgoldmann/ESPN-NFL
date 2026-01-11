"""ESPN player statistics MCP tool."""

import json
from typing import Any, Dict, Optional
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.player_stats import PlayerStatsAPI
from espn_nfl_mcp.schemas.player_stats import PlayerStatsResponse
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import validate_athlete_id


class PlayerStatsTool:
    """ESPN player statistics MCP tool."""
    
    def __init__(
        self, player_stats_api: PlayerStatsAPI, cache_manager: CacheManager
    ):
        """
        Initialize player statistics tool.
        
        Args:
            player_stats_api: Player statistics API client instance
            cache_manager: Cache manager instance
        """
        self.player_stats_api = player_stats_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_player_stats",
            description="Get detailed NFL player statistics for a specific player (season or game stats)",
            inputSchema={
                "type": "object",
                "properties": {
                    "athlete_id": {
                        "type": "string",
                        "description": "ESPN athlete/player ID",
                    },
                    "season": {
                        "type": "integer",
                        "description": "NFL season year",
                        "default": 2025,
                    },
                    "week": {
                        "type": "integer",
                        "description": "Week number (optional, if provided returns game stats, otherwise season stats)",
                        "minimum": 1,
                        "maximum": 22,
                    },
                },
                "required": ["athlete_id"],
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
        athlete_id = arguments.get("athlete_id")
        season = arguments.get("season", 2025)
        week = arguments.get("week")
        
        if not athlete_id:
            error_response = {"error": "athlete_id is required"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        if not validate_athlete_id(athlete_id):
            error_response = {"error": f"Invalid athlete_id format: {athlete_id}"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        # Build cache key
        cache_key_parts = ["player_stats", athlete_id, str(season)]
        if week:
            cache_key_parts.append(f"week_{week}")
        cache_key = ":".join(cache_key_parts)
        
        # Use static cache (stats change infrequently)
        cache_type = "static" if not week else "completed"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get player stats from API
            raw_response = await self.player_stats_api.get_player_stats(
                athlete_id, season=season, week=week
            )
            
            # Extract player stats
            stats_data = self.player_stats_api.extract_player_stats(
                raw_response, athlete_id
            )
            
            # Validate response with Pydantic
            stats_response = PlayerStatsResponse(**stats_data)
            
            # Convert to dict for JSON serialization
            response_dict = stats_response.model_dump()
            
            # Cache response
            self.cache_manager.set(cache_key, response_dict, cache_type=cache_type)
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            # Return error response
            error_response = {
                "error": str(e),
                "athlete_id": athlete_id,
                "season": season,
                "week": week,
                "statistics": {},
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

