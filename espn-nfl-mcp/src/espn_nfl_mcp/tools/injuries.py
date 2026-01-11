"""ESPN injuries MCP tool."""

import json
from typing import Any, Dict, Optional
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.injuries import InjuriesAPI
from espn_nfl_mcp.schemas.injuries import InjuriesResponse
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import validate_team_id


class InjuriesTool:
    """ESPN injuries MCP tool."""
    
    def __init__(self, injuries_api: InjuriesAPI, cache_manager: CacheManager):
        """
        Initialize injuries tool.
        
        Args:
            injuries_api: Injuries API client instance
            cache_manager: Cache manager instance
        """
        self.injuries_api = injuries_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_injuries",
            description="Get NFL injury reports, optionally filtered by team",
            inputSchema={
                "type": "object",
                "properties": {
                    "team_id": {
                        "type": "string",
                        "description": "ESPN team ID (optional, filters by team)",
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
        
        # Validate team_id if provided
        if team_id and not validate_team_id(team_id):
            error_response = {"error": f"Invalid team_id format: {team_id}"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        # Build cache key
        cache_key = f"injuries:{team_id}" if team_id else "injuries:all"
        
        # Use live cache (injuries update frequently)
        cache_type = "live"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get injuries from API
            raw_response = await self.injuries_api.get_injuries(team_id=team_id)
            
            # Extract injuries
            injuries_data = self.injuries_api.extract_injuries(raw_response)
            
            # Validate response with Pydantic
            injuries_response = InjuriesResponse(**injuries_data)
            
            # Convert to dict for JSON serialization
            response_dict = injuries_response.model_dump()
            
            # Cache response
            self.cache_manager.set(cache_key, response_dict, cache_type=cache_type)
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            # Return error response
            error_response = {
                "error": str(e),
                "team_id": team_id,
                "injuries": [],
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

