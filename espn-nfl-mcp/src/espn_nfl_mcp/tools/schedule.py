"""ESPN schedule MCP tool."""

import json
from typing import Any, Dict, Optional
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.schedule import ScheduleAPI
from espn_nfl_mcp.schemas.schedule import ScheduleResponse
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import validate_team_id


class ScheduleTool:
    """ESPN schedule MCP tool."""
    
    def __init__(self, schedule_api: ScheduleAPI, cache_manager: CacheManager):
        """
        Initialize schedule tool.
        
        Args:
            schedule_api: Schedule API client instance
            cache_manager: Cache manager instance
        """
        self.schedule_api = schedule_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_schedule",
            description="Get NFL team schedule or league-wide schedule",
            inputSchema={
                "type": "object",
                "properties": {
                    "team_id": {
                        "type": "string",
                        "description": "ESPN team ID (optional, if not provided returns all teams)",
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
        
        # Validate team_id if provided
        if team_id and not validate_team_id(team_id):
            error_response = {"error": f"Invalid team_id format: {team_id}"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        # Build cache key
        cache_key_parts = ["schedule"]
        if team_id:
            cache_key_parts.append(team_id)
        cache_key_parts.append(str(season))
        cache_key_parts.append(str(season_type))
        cache_key = ":".join(cache_key_parts)
        
        # Use static cache (schedules change infrequently)
        cache_type = "static"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get schedule from API
            raw_response = await self.schedule_api.get_schedule(
                team_id=team_id, season=season, season_type=season_type
            )
            
            # Extract schedule
            schedule_data = self.schedule_api.extract_schedule(raw_response, team_id=team_id)
            
            # Validate response with Pydantic
            schedule_response = ScheduleResponse(**schedule_data)
            
            # Convert to dict for JSON serialization
            response_dict = schedule_response.model_dump()
            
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
                "schedule": [],
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

