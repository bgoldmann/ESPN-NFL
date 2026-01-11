"""ESPN team statistics MCP tool."""

import json
from typing import Any, Dict, Optional
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.team_stats import TeamStatsAPI
from espn_nfl_mcp.schemas.team_stats import TeamStatsResponse
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import validate_team_id


class TeamStatsTool:
    """ESPN team statistics MCP tool."""
    
    def __init__(self, team_stats_api: TeamStatsAPI, cache_manager: CacheManager):
        """
        Initialize team statistics tool.
        
        Args:
            team_stats_api: Team statistics API client instance
            cache_manager: Cache manager instance
        """
        self.team_stats_api = team_stats_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_team_stats",
            description="Get NFL team performance statistics and rankings",
            inputSchema={
                "type": "object",
                "properties": {
                    "team_id": {
                        "type": "string",
                        "description": "ESPN team ID",
                    },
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
                "required": ["team_id"],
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
        team_id = arguments.get("team_id")
        season = arguments.get("season", 2025)
        season_type = arguments.get("season_type", 2)
        
        if not team_id:
            error_response = {"error": "team_id is required"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        if not validate_team_id(team_id):
            error_response = {"error": f"Invalid team_id format: {team_id}"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        # Build cache key
        cache_key = f"team_stats:{team_id}:{season}:{season_type}"
        
        # Use static cache (stats change infrequently)
        cache_type = "static"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get team stats from API
            raw_response = await self.team_stats_api.get_team_stats(
                team_id, season=season, season_type=season_type
            )
            
            # Extract team stats
            stats_data = self.team_stats_api.extract_team_stats(raw_response, team_id)
            
            # Validate response with Pydantic
            stats_response = TeamStatsResponse(**stats_data)
            
            # Convert to dict for JSON serialization
            response_dict = stats_response.model_dump()
            
            # Cache response
            self.cache_manager.set(cache_key, response_dict, cache_type=cache_type)
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            # Return error response
            error_response = {
                "error": str(e),
                "team_id": team_id,
                "season": season,
                "season_type": season_type,
                "statistics": {},
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

