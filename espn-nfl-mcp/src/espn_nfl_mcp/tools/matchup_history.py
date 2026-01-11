"""ESPN matchup history MCP tool."""

import json
from typing import Any, Dict, Optional
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.matchup_history import MatchupHistoryAPI
from espn_nfl_mcp.schemas.matchup_history import MatchupHistoryResponse
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import validate_team_id


class MatchupHistoryTool:
    """ESPN matchup history MCP tool."""
    
    def __init__(
        self, matchup_history_api: MatchupHistoryAPI, cache_manager: CacheManager
    ):
        """
        Initialize matchup history tool.
        
        Args:
            matchup_history_api: Matchup history API client instance
            cache_manager: Cache manager instance
        """
        self.matchup_history_api = matchup_history_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_matchup_history",
            description="Get historical matchup data between two NFL teams",
            inputSchema={
                "type": "object",
                "properties": {
                    "team_id_1": {
                        "type": "string",
                        "description": "First team ID",
                    },
                    "team_id_2": {
                        "type": "string",
                        "description": "Second team ID",
                    },
                    "limit": {
                        "type": "integer",
                        "description": "Number of recent matchups to return",
                        "default": 10,
                        "minimum": 1,
                        "maximum": 50,
                    },
                },
                "required": ["team_id_1", "team_id_2"],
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
        team_id_1 = arguments.get("team_id_1")
        team_id_2 = arguments.get("team_id_2")
        limit = arguments.get("limit", 10)
        
        if not team_id_1 or not team_id_2:
            error_response = {"error": "Both team_id_1 and team_id_2 are required"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        if not validate_team_id(team_id_1):
            error_response = {"error": f"Invalid team_id_1 format: {team_id_1}"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        if not validate_team_id(team_id_2):
            error_response = {"error": f"Invalid team_id_2 format: {team_id_2}"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        # Build cache key
        cache_key = f"matchup_history:{team_id_1}:{team_id_2}:{limit}"
        
        # Use static cache (historical data doesn't change)
        cache_type = "static"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get matchup history from API
            raw_response = await self.matchup_history_api.get_matchup_history(
                team_id_1, team_id_2, limit=limit
            )
            
            # Extract matchup history
            matchup_data = self.matchup_history_api.extract_matchup_history(
                raw_response, team_id_1, team_id_2, limit=limit
            )
            
            # Validate response with Pydantic
            matchup_response = MatchupHistoryResponse(**matchup_data)
            
            # Convert to dict for JSON serialization
            response_dict = matchup_response.model_dump()
            
            # Cache response
            self.cache_manager.set(cache_key, response_dict, cache_type=cache_type)
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            # Return error response
            error_response = {
                "error": str(e),
                "team_id_1": team_id_1,
                "team_id_2": team_id_2,
                "matchups": [],
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

