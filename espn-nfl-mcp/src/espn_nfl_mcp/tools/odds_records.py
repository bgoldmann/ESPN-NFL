"""ESPN odds records MCP tool."""

import json
from typing import Any, Dict
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.odds_records import OddsRecordsAPI
from espn_nfl_mcp.schemas.odds_records import OddsRecordsResponse
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import validate_team_id


class OddsRecordsTool:
    """ESPN odds records MCP tool."""
    
    def __init__(
        self, odds_records_api: OddsRecordsAPI, cache_manager: CacheManager
    ):
        """
        Initialize odds records tool.
        
        Args:
            odds_records_api: Odds records API client instance
            cache_manager: Cache manager instance
        """
        self.odds_records_api = odds_records_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_odds_records",
            description="Get NFL team betting records (performance as favorite/underdog, over/under record). Note: Data may be limited for current season - works best with completed games. Use The Odds API tools for comprehensive betting analytics.",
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
        
        if not team_id:
            error_response = {"error": "team_id is required"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        if not validate_team_id(team_id):
            error_response = {"error": f"Invalid team_id format: {team_id}"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        # Build cache key
        cache_key = f"odds_records:{team_id}:{season}"
        
        # Use static cache (records update after each game)
        cache_type = "static"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get odds records from API
            raw_response = await self.odds_records_api.get_odds_records(
                team_id, season
            )
            
            # Extract odds records
            records_data = self.odds_records_api.extract_odds_records(
                raw_response, team_id, season
            )
            
            # Validate response with Pydantic
            records_response = OddsRecordsResponse(**records_data)
            
            # Convert to dict for JSON serialization
            response_dict = records_response.model_dump()
            
            # Cache response
            self.cache_manager.set(cache_key, response_dict, cache_type=cache_type)
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            # Return error response
            error_response = {
                "error": str(e),
                "team_id": team_id,
                "season": season,
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

