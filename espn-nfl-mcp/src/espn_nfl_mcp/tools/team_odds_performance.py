"""ESPN team odds performance MCP tool."""

import json
from typing import Any, Dict, Optional
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.team_odds_performance import TeamOddsPerformanceAPI
from espn_nfl_mcp.schemas.team_odds_performance import TeamOddsPerformanceResponse
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import validate_team_id


class TeamOddsPerformanceTool:
    """ESPN team odds performance MCP tool."""
    
    def __init__(
        self,
        team_odds_performance_api: TeamOddsPerformanceAPI,
        cache_manager: CacheManager,
    ):
        """
        Initialize team odds performance tool.
        
        Args:
            team_odds_performance_api: Team odds performance API client instance
            cache_manager: Cache manager instance
        """
        self.team_odds_performance_api = team_odds_performance_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_team_odds_performance",
            description="Get NFL team historical performance relative to a specific provider's odds. Note: Data may be limited - use odds_get_historical_odds (The Odds API) combined with espn_team_stats for comprehensive analysis.",
            inputSchema={
                "type": "object",
                "properties": {
                    "team_id": {
                        "type": "string",
                        "description": "ESPN team ID",
                    },
                    "provider_id": {
                        "type": "string",
                        "description": "Betting provider ID (e.g., '8' for ESPN BET)",
                    },
                    "limit": {
                        "type": "integer",
                        "description": "Number of games to return",
                        "minimum": 1,
                        "maximum": 100,
                    },
                },
                "required": ["team_id", "provider_id"],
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
        provider_id = arguments.get("provider_id")
        limit = arguments.get("limit")
        
        if not team_id:
            error_response = {"error": "team_id is required"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        if not provider_id:
            error_response = {"error": "provider_id is required"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        if not validate_team_id(team_id):
            error_response = {"error": f"Invalid team_id format: {team_id}"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        # Build cache key
        cache_key_parts = ["team_odds_performance", team_id, provider_id]
        if limit:
            cache_key_parts.append(str(limit))
        cache_key = ":".join(cache_key_parts)
        
        # Use static cache (historical data doesn't change)
        cache_type = "static"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get team odds performance from API
            raw_response = await self.team_odds_performance_api.get_team_odds_performance(
                team_id, provider_id, limit=limit
            )
            
            # Extract team odds performance
            performance_data = self.team_odds_performance_api.extract_team_odds_performance(
                raw_response, team_id, provider_id
            )
            
            # Validate response with Pydantic
            performance_response = TeamOddsPerformanceResponse(**performance_data)
            
            # Convert to dict for JSON serialization
            response_dict = performance_response.model_dump()
            
            # Cache response
            self.cache_manager.set(cache_key, response_dict, cache_type=cache_type)
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            # Return error response
            error_response = {
                "error": str(e),
                "team_id": team_id,
                "provider_id": provider_id,
                "limit": limit,
                "games": [],
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

