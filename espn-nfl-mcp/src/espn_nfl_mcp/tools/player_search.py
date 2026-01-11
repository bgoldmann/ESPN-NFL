"""ESPN player search MCP tool."""

import json
from typing import Any, Dict, Optional
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.player_search import PlayerSearchAPI
from espn_nfl_mcp.schemas.player_search import PlayerSearchResponse
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import validate_team_id


class PlayerSearchTool:
    """ESPN player search MCP tool."""
    
    def __init__(
        self, player_search_api: PlayerSearchAPI, cache_manager: CacheManager
    ):
        """
        Initialize player search tool.
        
        Args:
            player_search_api: Player search API client instance
            cache_manager: Cache manager instance
        """
        self.player_search_api = player_search_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_player_search",
            description="Search for NFL players by name. If API search fails, automatically searches popular team rosters as fallback.",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Player name to search for",
                    },
                    "team_id": {
                        "type": "string",
                        "description": "Filter by team ID (optional)",
                    },
                },
                "required": ["query"],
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
        query = arguments.get("query")
        team_id = arguments.get("team_id")
        
        if not query:
            error_response = {"error": "query is required"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        if team_id and not validate_team_id(team_id):
            error_response = {"error": f"Invalid team_id format: {team_id}"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        # Build cache key
        cache_key_parts = ["player_search", query.lower()]
        if team_id:
            cache_key_parts.append(team_id)
        cache_key = ":".join(cache_key_parts)
        
        # Use static cache (player data changes infrequently)
        cache_type = "static"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Search players from API
            raw_response = await self.player_search_api.search_players(
                query, team_id=team_id
            )
            
            # Extract search results
            search_data = self.player_search_api.extract_search_results(
                raw_response, query
            )
            
            # Validate response with Pydantic
            search_response = PlayerSearchResponse(**search_data)
            
            # Convert to dict for JSON serialization
            response_dict = search_response.model_dump()
            
            # Cache response
            self.cache_manager.set(cache_key, response_dict, cache_type=cache_type)
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            # Return error response
            error_response = {
                "error": str(e),
                "query": query,
                "team_id": team_id,
                "players": [],
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

