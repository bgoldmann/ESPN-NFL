"""ESPN game summary MCP tool."""

import json
from typing import Any, Dict
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.summary import SummaryAPI
from espn_nfl_mcp.schemas.summary import GameSummaryResponse
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import validate_event_id


class SummaryTool:
    """ESPN game summary MCP tool."""
    
    def __init__(self, summary_api: SummaryAPI, cache_manager: CacheManager):
        """
        Initialize summary tool.
        
        Args:
            summary_api: Summary API client instance
            cache_manager: Cache manager instance
        """
        self.summary_api = summary_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_summary",
            description="Get comprehensive NFL game summary with stats, leaders, and weather",
            inputSchema={
                "type": "object",
                "properties": {
                    "event_id": {
                        "type": "string",
                        "description": "ESPN event ID for the game",
                    },
                },
                "required": ["event_id"],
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
        event_id = arguments.get("event_id")
        
        if not event_id:
            error_response = {"error": "event_id is required"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        if not validate_event_id(event_id):
            error_response = {"error": f"Invalid event_id format: {event_id}"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        # Build cache key
        cache_key = f"summary:{event_id}"
        
        # Determine cache type (check if game is likely completed)
        # For simplicity, use "completed" cache (5 minutes)
        cache_type = "completed"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get summary from API
            raw_response = await self.summary_api.get_summary(event_id)
            
            # Extract data
            weather = self.summary_api.extract_weather(raw_response)
            top_performers = self.summary_api.extract_top_performers(raw_response)
            team_stats = self.summary_api.extract_team_stats(raw_response)
            game_info = self.summary_api.extract_game_info(raw_response)
            
            # Extract final score
            competition = raw_response.get("header", {}).get("competitions", [{}])[0]
            competitors = competition.get("competitors", [])
            
            final_score = None
            if len(competitors) >= 2:
                home_score = None
                away_score = None
                
                for competitor in competitors:
                    score = competitor.get("score")
                    if competitor.get("homeAway") == "home":
                        home_score = score
                    elif competitor.get("homeAway") == "away":
                        away_score = score
                
                if home_score is not None and away_score is not None:
                    final_score = f"{away_score}-{home_score}"  # Away-Home format
            
            # Build response
            response_data = {
                "event_id": event_id,
                "final_score": final_score,
                "top_performers": top_performers,
                "team_stats": team_stats,
                "weather": weather,
                "game_info": game_info,
            }
            
            # Validate response with Pydantic
            summary_response = GameSummaryResponse(**response_data)
            
            # Convert to dict for JSON serialization
            response_dict = summary_response.model_dump()
            
            # Cache response
            self.cache_manager.set(cache_key, response_dict, cache_type=cache_type)
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            # Return error response
            error_response = {
                "error": str(e),
                "event_id": event_id,
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

