"""ESPN scoreboard MCP tool."""

import json
from typing import Any, Dict
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.scoreboard import ScoreboardAPI
from espn_nfl_mcp.schemas.scoreboard import ScoreboardResponse
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import normalize_date


class ScoreboardTool:
    """ESPN scoreboard MCP tool."""
    
    def __init__(self, scoreboard_api: ScoreboardAPI, cache_manager: CacheManager):
        """
        Initialize scoreboard tool.
        
        Args:
            scoreboard_api: Scoreboard API client instance
            cache_manager: Cache manager instance
        """
        self.scoreboard_api = scoreboard_api
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """
        Get MCP tool definition.
        
        Returns:
            Tool definition
        """
        return Tool(
            name="espn_scoreboard",
            description="Get NFL scoreboard with games, scores, and statuses for a specific date",
            inputSchema={
                "type": "object",
                "properties": {
                    "date": {
                        "type": "string",
                        "description": "Date in YYYYMMDD format or 'today' or 'tomorrow'",
                        "default": "today",
                    },
                    "week": {
                        "type": "integer",
                        "description": "Week number (1-18 for regular season, optional)",
                        "minimum": 1,
                        "maximum": 22,
                    },
                    "season_type": {
                        "type": "integer",
                        "description": "Season type: 2=regular, 3=playoffs (optional)",
                        "enum": [2, 3],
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
        date = arguments.get("date", "today")
        week = arguments.get("week")
        season_type = arguments.get("season_type")
        
        # Normalize date for cache key
        normalized_date = normalize_date(date)
        
        # Build cache key
        cache_key_parts = [normalized_date]
        if week is not None:
            cache_key_parts.append(f"week_{week}")
        if season_type is not None:
            cache_key_parts.append(f"season_{season_type}")
        cache_key = "scoreboard:" + ":".join(cache_key_parts)
        
        # Determine cache type (live games need frequent updates)
        # For simplicity, use "live" if date is today, otherwise "completed"
        cache_type = "live" if normalized_date == normalize_date("today") else "completed"
        
        # Check cache first
        cached_response = self.cache_manager.get(cache_key, cache_type=cache_type)
        if cached_response:
            return [TextContent(type="text", text=json.dumps(cached_response, indent=2))]
        
        try:
            # Get scoreboard from API
            raw_response = await self.scoreboard_api.get_scoreboard(
                date=date, week=week, season_type=season_type
            )
            
            # Extract games
            games = self.scoreboard_api.extract_games(raw_response)
            
            # Build response
            response_data = {
                "date": normalized_date,
                "games": games,
            }
            
            # Validate response with Pydantic
            scoreboard_response = ScoreboardResponse(**response_data)
            
            # Convert to dict for JSON serialization
            response_dict = scoreboard_response.model_dump()
            
            # Cache response
            self.cache_manager.set(cache_key, response_dict, cache_type=cache_type)
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            # Return error response
            error_response = {
                "error": str(e),
                "date": normalized_date,
                "games": [],
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

