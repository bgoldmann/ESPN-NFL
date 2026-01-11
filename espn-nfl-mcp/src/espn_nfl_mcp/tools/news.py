"""ESPN news MCP tool."""

import json
from typing import Any, Dict, Optional
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.news import NewsAPI
from espn_nfl_mcp.schemas.news import NewsResponse
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import validate_team_id


class NewsTool:
    """ESPN news MCP tool."""
    
    def __init__(self, news_api: NewsAPI, cache_manager: CacheManager):
        """
        Initialize news tool.
        
        Args:
            news_api: News API client instance
            cache_manager: Cache manager instance
        """
        self.news_api = news_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_news",
            description="Get latest NFL news articles, optionally filtered by team",
            inputSchema={
                "type": "object",
                "properties": {
                    "limit": {
                        "type": "integer",
                        "description": "Number of articles to return (1-100)",
                        "minimum": 1,
                        "maximum": 100,
                        "default": 50,
                    },
                    "team_id": {
                        "type": "string",
                        "description": "ESPN team ID (optional, filters news by team)",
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
        limit = arguments.get("limit", 50)
        team_id = arguments.get("team_id")
        
        # Validate team_id if provided
        if team_id and not validate_team_id(team_id):
            error_response = {"error": f"Invalid team_id format: {team_id}"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        # Build cache key
        cache_key_parts = ["news"]
        if team_id:
            cache_key_parts.append(team_id)
        cache_key_parts.append(str(limit))
        cache_key = ":".join(cache_key_parts)
        
        # Use live cache (news updates frequently)
        cache_type = "live"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get news from API
            raw_response = await self.news_api.get_news(limit=limit, team_id=team_id)
            
            # Extract news
            news_data = self.news_api.extract_news(raw_response)
            
            # Validate response with Pydantic
            news_response = NewsResponse(**news_data)
            
            # Convert to dict for JSON serialization
            response_dict = news_response.model_dump()
            
            # Cache response
            self.cache_manager.set(cache_key, response_dict, cache_type=cache_type)
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            # Return error response
            error_response = {
                "error": str(e),
                "limit": limit,
                "team_id": team_id,
                "articles": [],
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

