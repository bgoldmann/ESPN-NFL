"""ESPN draft MCP tool."""

import json
from typing import Any, Dict, Optional
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.draft import DraftAPI
from espn_nfl_mcp.schemas.draft import DraftResponse
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import validate_team_id


class DraftTool:
    """ESPN draft MCP tool."""
    
    def __init__(self, draft_api: DraftAPI, cache_manager: CacheManager):
        """
        Initialize draft tool.
        
        Args:
            draft_api: Draft API client instance
            cache_manager: Cache manager instance
        """
        self.draft_api = draft_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_draft",
            description="Get NFL draft information for a specific year",
            inputSchema={
                "type": "object",
                "properties": {
                    "year": {
                        "type": "integer",
                        "description": "NFL draft year",
                        "default": 2025,
                    },
                    "team_id": {
                        "type": "string",
                        "description": "Filter by team ID (optional)",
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
        year = arguments.get("year", 2025)
        team_id = arguments.get("team_id")
        
        # Validate team_id if provided
        if team_id and not validate_team_id(team_id):
            error_response = {"error": f"Invalid team_id format: {team_id}"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        # Build cache key
        cache_key_parts = ["draft", str(year)]
        if team_id:
            cache_key_parts.append(team_id)
        cache_key = ":".join(cache_key_parts)
        
        # Use static cache (draft data doesn't change after draft)
        cache_type = "static"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get draft from API
            raw_response = await self.draft_api.get_draft(year, team_id=team_id)
            
            # Extract draft
            draft_data = self.draft_api.extract_draft(raw_response, year)
            
            # Validate response with Pydantic
            draft_response = DraftResponse(**draft_data)
            
            # Convert to dict for JSON serialization
            response_dict = draft_response.model_dump()
            
            # Cache response
            self.cache_manager.set(cache_key, response_dict, cache_type=cache_type)
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            # Return error response
            error_response = {
                "error": str(e),
                "year": year,
                "team_id": team_id,
                "picks": [],
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

