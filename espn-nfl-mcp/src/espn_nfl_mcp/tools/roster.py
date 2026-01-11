"""ESPN roster MCP tool."""

import json
from typing import Any, Dict
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.roster import RosterAPI
from espn_nfl_mcp.schemas.roster import RosterResponse
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import validate_team_id


class RosterTool:
    """ESPN roster MCP tool."""
    
    def __init__(self, roster_api: RosterAPI, cache_manager: CacheManager):
        """
        Initialize roster tool.
        
        Args:
            roster_api: Roster API client instance
            cache_manager: Cache manager instance
        """
        self.roster_api = roster_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_roster",
            description="Get NFL team roster with player information",
            inputSchema={
                "type": "object",
                "properties": {
                    "team_id": {
                        "type": "string",
                        "description": "ESPN team ID",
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
        cache_key = f"roster:{team_id}"
        
        # Use static cache (rosters change infrequently)
        cache_type = "static"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get roster from API
            raw_response = await self.roster_api.get_roster(team_id)
            
            # Extract roster
            roster_data = self.roster_api.extract_roster(raw_response, team_id)
            
            # Validate response with Pydantic
            roster_response = RosterResponse(**roster_data)
            
            # Convert to dict for JSON serialization
            response_dict = roster_response.model_dump()
            
            # Cache response
            self.cache_manager.set(cache_key, response_dict, cache_type=cache_type)
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            # Return error response
            error_response = {
                "error": str(e),
                "team_id": team_id,
                "roster": [],
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

