"""MCP tools for The Odds API odds data."""

import json
from typing import Dict, Any, Optional
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.the_odds_api_base import TheOddsAPIClient
from espn_nfl_mcp.api.the_odds_api_odds import TheOddsAPIOddsAPI
from espn_nfl_mcp.schemas.the_odds_api import OddsResponse, SportsbookComparison, BestLines
from espn_nfl_mcp.cache import CacheManager


class TheOddsAPIOddsTool:
    """MCP tool for getting NFL odds from The Odds API."""
    
    def __init__(
        self,
        api_client: TheOddsAPIClient,
        cache_manager: CacheManager,
    ):
        """
        Initialize odds tool.
        
        Args:
            api_client: The Odds API client
            cache_manager: Cache manager instance
        """
        self.odds_api = TheOddsAPIOddsAPI(api_client)
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """Get tool definition."""
        return Tool(
            name="odds_get_nfl_odds",
            description="Get current NFL odds from multiple sportsbooks via The Odds API",
            inputSchema={
                "type": "object",
                "properties": {
                    "regions": {
                        "type": "string",
                        "description": "Comma-separated regions (us, uk, au, eu). Default: us",
                        "default": "us",
                    },
                    "markets": {
                        "type": "string",
                        "description": "Comma-separated markets (h2h, spreads, totals). Default: h2h,spreads,totals",
                        "default": "h2h,spreads,totals",
                    },
                    "odds_format": {
                        "type": "string",
                        "description": "Odds format: american or decimal. Default: american",
                        "enum": ["american", "decimal"],
                        "default": "american",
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
        regions = arguments.get("regions", "us")
        markets = arguments.get("markets", "h2h,spreads,totals")
        odds_format = arguments.get("odds_format", "american")
        
        cache_key = f"the_odds_api:nfl_odds:{regions}:{markets}:{odds_format}"
        cache_type = "live"  # Odds update frequently
        
        # Check cache
        cached = self.cache_manager.get(cache_key)
        if cached:
            return [TextContent(type="text", text=json.dumps(cached, indent=2))]
        
        try:
            raw_response = await self.odds_api.get_nfl_odds(
                regions=regions,
                markets=markets,
                odds_format=odds_format,
            )
            odds_data = self.odds_api.extract_odds(raw_response)
            
            odds_response = OddsResponse(**odds_data)
            response_dict = odds_response.model_dump()
            
            # Cache for 5 minutes (odds update frequently)
            self.cache_manager.set(cache_key, response_dict, cache_type="live")
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            error_response = {
                "error": str(e),
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]


class TheOddsAPIEventOddsTool:
    """MCP tool for getting specific event odds."""
    
    def __init__(
        self,
        api_client: TheOddsAPIClient,
        cache_manager: CacheManager,
    ):
        """
        Initialize event odds tool.
        
        Args:
            api_client: The Odds API client
            cache_manager: Cache manager instance
        """
        self.odds_api = TheOddsAPIOddsAPI(api_client)
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """Get tool definition."""
        return Tool(
            name="odds_get_event_odds",
            description="Get odds for a specific NFL game/event from The Odds API",
            inputSchema={
                "type": "object",
                "properties": {
                    "event_id": {
                        "type": "string",
                        "description": "Event ID from odds response",
                    },
                    "regions": {
                        "type": "string",
                        "description": "Comma-separated regions (us, uk, au, eu). Default: us",
                        "default": "us",
                    },
                    "markets": {
                        "type": "string",
                        "description": "Comma-separated markets (h2h, spreads, totals). Default: h2h,spreads,totals",
                        "default": "h2h,spreads,totals",
                    },
                    "odds_format": {
                        "type": "string",
                        "description": "Odds format: american or decimal. Default: american",
                        "enum": ["american", "decimal"],
                        "default": "american",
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
        event_id = arguments.get("event_id")
        if not event_id:
            error_response = {"error": "event_id is required"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        regions = arguments.get("regions", "us")
        markets = arguments.get("markets", "h2h,spreads,totals")
        odds_format = arguments.get("odds_format", "american")
        
        cache_key = f"the_odds_api:event:{event_id}:{regions}:{markets}:{odds_format}"
        cache_type = "live"
        
        # Check cache
        cached = self.cache_manager.get(cache_key)
        if cached:
            return [TextContent(type="text", text=json.dumps(cached, indent=2))]
        
        try:
            raw_response = await self.odds_api.get_event_odds(
                event_id=event_id,
                regions=regions,
                markets=markets,
                odds_format=odds_format,
            )
            
            # Extract single event
            odds_data = self.odds_api.extract_odds([raw_response])
            
            response_dict = odds_data
            if odds_data.get("games"):
                response_dict = odds_data["games"][0]
            
            # Cache for 5 minutes
            self.cache_manager.set(cache_key, response_dict, cache_type="live")
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            error_response = {
                "error": str(e),
                "event_id": event_id,
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]


class TheOddsAPIHistoricalOddsTool:
    """MCP tool for getting historical odds."""
    
    def __init__(
        self,
        api_client: TheOddsAPIClient,
        cache_manager: CacheManager,
    ):
        """
        Initialize historical odds tool.
        
        Args:
            api_client: The Odds API client
            cache_manager: Cache manager instance
        """
        self.odds_api = TheOddsAPIOddsAPI(api_client)
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """Get tool definition."""
        return Tool(
            name="odds_get_historical_odds",
            description="Get historical odds for completed NFL games from The Odds API",
            inputSchema={
                "type": "object",
                "properties": {
                    "event_ids": {
                        "type": "string",
                        "description": "Comma-separated event IDs (optional)",
                    },
                    "commence_time_from": {
                        "type": "string",
                        "description": "ISO 8601 timestamp for start of range (optional)",
                    },
                    "commence_time_to": {
                        "type": "string",
                        "description": "ISO 8601 timestamp for end of range (optional)",
                    },
                    "regions": {
                        "type": "string",
                        "description": "Comma-separated regions (us, uk, au, eu). Default: us",
                        "default": "us",
                    },
                    "markets": {
                        "type": "string",
                        "description": "Comma-separated markets (h2h, spreads, totals). Default: h2h,spreads,totals",
                        "default": "h2h,spreads,totals",
                    },
                    "odds_format": {
                        "type": "string",
                        "description": "Odds format: american or decimal. Default: american",
                        "enum": ["american", "decimal"],
                        "default": "american",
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
        event_ids = arguments.get("event_ids")
        commence_time_from = arguments.get("commence_time_from")
        commence_time_to = arguments.get("commence_time_to")
        regions = arguments.get("regions", "us")
        markets = arguments.get("markets", "h2h,spreads,totals")
        odds_format = arguments.get("odds_format", "american")
        
        cache_key = f"the_odds_api:historical:{event_ids or 'all'}:{commence_time_from}:{commence_time_to}:{regions}:{markets}"
        cache_type = "completed"  # Historical data doesn't change
        
        # Check cache
        cached = self.cache_manager.get(cache_key)
        if cached:
            return [TextContent(type="text", text=json.dumps(cached, indent=2))]
        
        try:
            raw_response = await self.odds_api.get_historical_odds(
                event_ids=event_ids,
                commence_time_from=commence_time_from,
                commence_time_to=commence_time_to,
                regions=regions,
                markets=markets,
                odds_format=odds_format,
            )
            odds_data = self.odds_api.extract_odds(raw_response)
            
            odds_response = OddsResponse(**odds_data)
            response_dict = odds_response.model_dump()
            
            # Cache for 1 hour (historical data doesn't change)
            self.cache_manager.set(cache_key, response_dict, cache_type="completed")
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            error_response = {
                "error": str(e),
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]


class TheOddsAPICompareSportsbooksTool:
    """MCP tool for comparing odds across sportsbooks."""
    
    def __init__(
        self,
        api_client: TheOddsAPIClient,
        cache_manager: CacheManager,
    ):
        """
        Initialize compare sportsbooks tool.
        
        Args:
            api_client: The Odds API client
            cache_manager: Cache manager instance
        """
        self.odds_api = TheOddsAPIOddsAPI(api_client)
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """Get tool definition."""
        return Tool(
            name="odds_compare_sportsbooks",
            description="Compare odds across sportsbooks for a specific NFL game",
            inputSchema={
                "type": "object",
                "properties": {
                    "event_id": {
                        "type": "string",
                        "description": "Event ID from odds response",
                    },
                    "market": {
                        "type": "string",
                        "description": "Market type (h2h, spreads, totals). Default: h2h",
                        "enum": ["h2h", "spreads", "totals"],
                        "default": "h2h",
                    },
                    "regions": {
                        "type": "string",
                        "description": "Comma-separated regions (us, uk, au, eu). Default: us",
                        "default": "us",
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
        event_id = arguments.get("event_id")
        if not event_id:
            error_response = {"error": "event_id is required"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        market = arguments.get("market", "h2h")
        regions = arguments.get("regions", "us")
        
        cache_key = f"the_odds_api:compare:{event_id}:{market}:{regions}"
        cache_type = "live"
        
        # Check cache
        cached = self.cache_manager.get(cache_key)
        if cached:
            return [TextContent(type="text", text=json.dumps(cached, indent=2))]
        
        try:
            # Get event odds first
            raw_response = await self.odds_api.get_event_odds(
                event_id=event_id,
                regions=regions,
                markets=market,
            )
            
            # Compare across sportsbooks
            comparison = self.odds_api.compare_sportsbooks(raw_response, market=market)
            
            comparison_response = SportsbookComparison(**comparison)
            response_dict = comparison_response.model_dump()
            
            # Cache for 5 minutes
            self.cache_manager.set(cache_key, response_dict, cache_type="live")
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            error_response = {
                "error": str(e),
                "event_id": event_id,
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]


class TheOddsAPIBestLinesTool:
    """MCP tool for finding best odds lines."""
    
    def __init__(
        self,
        api_client: TheOddsAPIClient,
        cache_manager: CacheManager,
    ):
        """
        Initialize best lines tool.
        
        Args:
            api_client: The Odds API client
            cache_manager: Cache manager instance
        """
        self.odds_api = TheOddsAPIOddsAPI(api_client)
        self.cache_manager = cache_manager
    
    def get_tool_definition(self) -> Tool:
        """Get tool definition."""
        return Tool(
            name="odds_get_best_lines",
            description="Find best odds (highest value) for each outcome across sportsbooks",
            inputSchema={
                "type": "object",
                "properties": {
                    "event_id": {
                        "type": "string",
                        "description": "Event ID from odds response",
                    },
                    "market": {
                        "type": "string",
                        "description": "Market type (h2h, spreads, totals). Default: h2h",
                        "enum": ["h2h", "spreads", "totals"],
                        "default": "h2h",
                    },
                    "regions": {
                        "type": "string",
                        "description": "Comma-separated regions (us, uk, au, eu). Default: us",
                        "default": "us",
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
        event_id = arguments.get("event_id")
        if not event_id:
            error_response = {"error": "event_id is required"}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
        
        market = arguments.get("market", "h2h")
        regions = arguments.get("regions", "us")
        
        cache_key = f"the_odds_api:best_lines:{event_id}:{market}:{regions}"
        cache_type = "live"
        
        # Check cache
        cached = self.cache_manager.get(cache_key)
        if cached:
            return [TextContent(type="text", text=json.dumps(cached, indent=2))]
        
        try:
            # Get event odds first
            raw_response = await self.odds_api.get_event_odds(
                event_id=event_id,
                regions=regions,
                markets=market,
            )
            
            # Find best lines
            best_lines = self.odds_api.get_best_lines(raw_response, market=market)
            
            best_lines_response = BestLines(**best_lines)
            response_dict = best_lines_response.model_dump()
            
            # Cache for 5 minutes
            self.cache_manager.set(cache_key, response_dict, cache_type="live")
            
            return [TextContent(type="text", text=json.dumps(response_dict, indent=2))]
        
        except Exception as e:
            error_response = {
                "error": str(e),
                "event_id": event_id,
            }
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

