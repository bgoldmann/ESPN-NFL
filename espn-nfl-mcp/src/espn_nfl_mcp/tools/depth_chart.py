"""ESPN depth chart MCP tool."""

import json
from typing import Any, Dict, Optional
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.depth_chart import DepthChartAPI
from espn_nfl_mcp.schemas.depth_chart import DepthChartResponse
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import validate_team_id


class DepthChartTool:
    """ESPN depth chart MCP tool."""
    
    def __init__(
        self, depth_chart_api: DepthChartAPI, cache_manager: CacheManager
    ):
        """
        Initialize depth chart tool.
        
        Args:
            depth_chart_api: Depth chart API client instance
            cache_manager: Cache manager instance
        """
        self.depth_chart_api = depth_chart_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_depth_chart",
            description="Get NFL team depth chart showing starters and backups by position",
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
        cache_key = f"depth_chart:{team_id}:{season}"
        
        # Use static cache (depth charts change infrequently)
        cache_type = "static"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get depth chart from API
            raw_response = await self.depth_chart_api.get_depth_chart(
                team_id, season=season
            )
            
            # Extract depth chart
            depth_chart_data = self.depth_chart_api.extract_depth_chart(
                raw_response, team_id
            )
            
            # Validate response with Pydantic
            depth_chart_response = DepthChartResponse(**depth_chart_data)
            
            # Convert to dict for JSON serialization
            response_dict = depth_chart_response.model_dump()
            
            # Cache response
            self.cache_manager.set(cache_key, response_dict, cache_type=cache_type)
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            # Return error response
            error_response = {
                "error": str(e),
                "team_id": team_id,
                "season": season,
                "depth_chart": {},
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

