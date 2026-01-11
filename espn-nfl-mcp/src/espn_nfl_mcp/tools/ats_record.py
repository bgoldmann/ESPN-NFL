"""ESPN ATS record MCP tool."""

import json
from typing import Any, Dict, Optional
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.ats_record import ATSRecordAPI
from espn_nfl_mcp.schemas.ats_record import ATSRecordResponse
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import validate_team_id


class ATSRecordTool:
    """ESPN ATS record MCP tool."""
    
    def __init__(self, ats_record_api: ATSRecordAPI, cache_manager: CacheManager):
        """
        Initialize ATS record tool.
        
        Args:
            ats_record_api: ATS record API client instance
            cache_manager: Cache manager instance
        """
        self.ats_record_api = ats_record_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_ats_record",
            description="Get NFL team performance record against the point spread (ATS) for a season. Note: Data may be limited for current season - works best with completed games. Use espn_team_stats combined with espn_event_odds to calculate ATS manually.",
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
        cache_key = f"ats_record:{team_id}:{season}:{season_type}"
        
        # Use static cache (ATS records update after each game)
        cache_type = "static"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get ATS record from API
            raw_response = await self.ats_record_api.get_ats_record(
                team_id, season, season_type=season_type
            )
            
            # Extract ATS record
            ats_data = self.ats_record_api.extract_ats_record(
                raw_response, team_id, season
            )
            
            # Validate response with Pydantic
            ats_response = ATSRecordResponse(**ats_data)
            
            # Convert to dict for JSON serialization
            response_dict = ats_response.model_dump()
            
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
                "ats_record": {},
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

