"""ESPN team MCP tool."""

import json
from typing import Any, Dict
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.team import TeamAPI
from espn_nfl_mcp.schemas.team import TeamResponse
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import validate_team_id


class TeamTool:
    """ESPN team MCP tool."""
    
    def __init__(self, team_api: TeamAPI, cache_manager: CacheManager):
        """
        Initialize team tool.
        
        Args:
            team_api: Team API client instance
            cache_manager: Cache manager instance
        """
        self.team_api = team_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_team",
            description="Get NFL team metadata and information",
            inputSchema={
                "type": "object",
                "properties": {
                    "team_id": {
                        "type": "string",
                        "description": "ESPN team ID (e.g., '12' for Kansas City Chiefs)",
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
        
        if not team_id:
            error_response = {"error": "team_id is required"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        if not validate_team_id(team_id):
            error_response = {"error": f"Invalid team_id format: {team_id}"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        # Build cache key
        cache_key = f"team:{team_id}"
        
        # Use static cache (team info changes infrequently)
        cache_type = "static"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get team from API
            raw_response = await self.team_api.get_team(team_id)
            
            # Extract team data
            team_data = self.team_api.extract_team_data(raw_response)
            
            # Validate response with Pydantic
            team_response = TeamResponse(**team_data)
            
            # Convert to dict for JSON serialization
            response_dict = team_response.model_dump()
            
            # Cache response
            self.cache_manager.set(cache_key, response_dict, cache_type=cache_type)
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            # Return error response
            error_response = {
                "error": str(e),
                "team_id": team_id,
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

