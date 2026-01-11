"""MCP tool for The Odds API sports list."""

import json
from typing import Dict, Any
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.the_odds_api_base import TheOddsAPIClient
from espn_nfl_mcp.api.the_odds_api_sports import TheOddsAPISportsAPI
from espn_nfl_mcp.schemas.the_odds_api import SportsResponse
from espn_nfl_mcp.cache import CacheManager


class TheOddsAPISportsTool:
    """MCP tool for listing available sports from The Odds API."""
    
    def __init__(
        self,
        api_client: TheOddsAPIClient,
        cache_manager: CacheManager,
    ):
        """
        Initialize sports tool.
        
        Args:
            api_client: The Odds API client
            cache_manager: Cache manager instance
        """
        self.sports_api = TheOddsAPISportsAPI(api_client)
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """Get tool definition."""
        return Tool(
            name="odds_list_sports",
            description="Get list of available sports from The Odds API",
            inputSchema={
                "type": "object",
                "properties": {},
            },
        )
    
    async def handle(self, arguments: Dict[str, Any]) -> list[TextContent]:
        """
        Handle tool call.
        
        Args:
            arguments: Tool arguments (none for this tool)
        
        Returns:
            Tool response content
        """
        cache_key = "the_odds_api:sports"
        cache_type = "static"  # Sports list changes rarely
        
        # Check cache
        cached = self.cache_manager.get(cache_key)
        if cached:
            return [TextContent(type="text", text=json.dumps(cached, indent=2))]
        
        try:
            raw_response = await self.sports_api.get_sports()
            sports_data = self.sports_api.extract_sports(raw_response)
            
            sports_response = SportsResponse(**sports_data)
            response_dict = sports_response.model_dump()
            
            # Cache for 24 hours (sports list rarely changes)
            self.cache_manager.set(cache_key, response_dict, cache_type="static")
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            error_response = {
                "error": str(e),
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

