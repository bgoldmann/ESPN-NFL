"""MCP tools for The Odds API."""

import json
from typing import Dict, Any, List, Optional
from mcp.types import Tool, TextContent

from espn_nfl_mcp.api.the_odds_api import TheOddsAPIClient, TheOddsAPIError
from espn_nfl_mcp.schemas.the_odds_api import (
    SportsListResponse,
    OddsResponse,
    EventOddsResponse,
    HistoricalOddsResponse,
    SportsbookComparison,
    BestLinesResponse,
    OddsEvent,
)


class TheOddsAPITools:
    """MCP tools for The Odds API."""
    
    def __init__(
        self,
        api_client: TheOddsAPIClient,
    ):
        """
        Initialize The Odds API tools.
        
        Args:
            api_client: The Odds API client instance
        """
        self.api_client = api_client
    
    def get_tool_definitions(self) -> List[Tool]:
        """Get all tool definitions."""
        return [
            self._get_list_sports_tool(),
            self._get_nfl_odds_tool(),
            self._get_event_odds_tool(),
            self._get_historical_odds_tool(),
            self._get_compare_sportsbooks_tool(),
            self._get_best_lines_tool(),
        ]
    
    def _get_list_sports_tool(self) -> Tool:
        """Get list sports tool definition."""
        return Tool(
            name="odds_list_sports",
            description="Get list of available sports from The Odds API",
            inputSchema={
                "type": "object",
                "properties": {},
            },
        )
    
    def _get_nfl_odds_tool(self) -> Tool:
        """Get NFL odds tool definition."""
        return Tool(
            name="odds_get_nfl_odds",
            description="Get current NFL betting odds from multiple sportsbooks (DraftKings, FanDuel, BetMGM, etc.)",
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
                        "enum": ["american", "decimal"],
                        "description": "Odds format. Default: american",
                        "default": "american",
                    },
                },
            },
        )
    
    def _get_event_odds_tool(self) -> Tool:
        """Get event odds tool definition."""
        return Tool(
            name="odds_get_event_odds",
            description="Get betting odds for a specific NFL game/event from all sportsbooks",
            inputSchema={
                "type": "object",
                "properties": {
                    "event_id": {
                        "type": "string",
                        "description": "Event ID from odds response",
                    },
                    "regions": {
                        "type": "string",
                        "description": "Comma-separated regions. Default: us",
                        "default": "us",
                    },
                    "markets": {
                        "type": "string",
                        "description": "Comma-separated markets. Default: h2h,spreads,totals",
                        "default": "h2h,spreads,totals",
                    },
                    "odds_format": {
                        "type": "string",
                        "enum": ["american", "decimal"],
                        "description": "Odds format. Default: american",
                        "default": "american",
                    },
                },
                "required": ["event_id"],
            },
        )
    
    def _get_historical_odds_tool(self) -> Tool:
        """Get historical odds tool definition."""
        return Tool(
            name="odds_get_historical_odds",
            description="Get historical betting odds for completed NFL games (for CLV analysis)",
            inputSchema={
                "type": "object",
                "properties": {
                    "event_ids": {
                        "type": "string",
                        "description": "Comma-separated event IDs (optional)",
                    },
                    "commence_time_from": {
                        "type": "string",
                        "description": "ISO 8601 timestamp for start date (optional)",
                    },
                    "commence_time_to": {
                        "type": "string",
                        "description": "ISO 8601 timestamp for end date (optional)",
                    },
                    "regions": {
                        "type": "string",
                        "description": "Comma-separated regions. Default: us",
                        "default": "us",
                    },
                    "markets": {
                        "type": "string",
                        "description": "Comma-separated markets. Default: h2h,spreads,totals",
                        "default": "h2h,spreads,totals",
                    },
                },
            },
        )
    
    def _get_compare_sportsbooks_tool(self) -> Tool:
        """Get compare sportsbooks tool definition."""
        return Tool(
            name="odds_compare_sportsbooks",
            description="Compare betting odds across all sportsbooks for a specific NFL game",
            inputSchema={
                "type": "object",
                "properties": {
                    "event_id": {
                        "type": "string",
                        "description": "Event ID from odds response",
                    },
                    "market": {
                        "type": "string",
                        "enum": ["h2h", "spreads", "totals"],
                        "description": "Market type to compare. Default: h2h",
                        "default": "h2h",
                    },
                },
                "required": ["event_id"],
            },
        )
    
    def _get_best_lines_tool(self) -> Tool:
        """Get best lines tool definition."""
        return Tool(
            name="odds_get_best_lines",
            description="Find the best betting odds (highest value) across all sportsbooks for a specific NFL game",
            inputSchema={
                "type": "object",
                "properties": {
                    "event_id": {
                        "type": "string",
                        "description": "Event ID from odds response",
                    },
                    "market": {
                        "type": "string",
                        "enum": ["h2h", "spreads", "totals"],
                        "description": "Market type. Default: h2h",
                        "default": "h2h",
                    },
                },
                "required": ["event_id"],
            },
        )
    
    async def handle_list_sports(self, arguments: Dict[str, Any]) -> List[TextContent]:
        """Handle list sports tool call."""
        try:
            sports = await self.api_client.list_sports()
            response = SportsListResponse(sports=sports)
            return [TextContent(type="text", text=json.dumps(response.model_dump(), indent=2))]
        except TheOddsAPIError as e:
            error_response = {"error": str(e)}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
    
    async def handle_get_nfl_odds(
        self,
        arguments: Dict[str, Any],
    ) -> List[TextContent]:
        """Handle get NFL odds tool call."""
        try:
            regions = arguments.get("regions", "us")
            markets = arguments.get("markets", "h2h,spreads,totals")
            odds_format = arguments.get("odds_format", "american")
            
            events = await self.api_client.get_odds(
                sport="americanfootball_nfl",
                regions=regions,
                markets=markets,
                odds_format=odds_format,
            )
            
            # Convert to OddsEvent models
            odds_events = []
            for event in events:
                try:
                    odds_events.append(OddsEvent(**event))
                except Exception:
                    # Skip invalid events
                    continue
            
            response = OddsResponse(events=odds_events, count=len(odds_events))
            return [TextContent(type="text", text=json.dumps(response.model_dump(), indent=2))]
        except TheOddsAPIError as e:
            error_response = {"error": str(e)}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
    
    async def handle_get_event_odds(
        self,
        arguments: Dict[str, Any],
    ) -> List[TextContent]:
        """Handle get event odds tool call."""
        try:
            event_id = arguments["event_id"]
            regions = arguments.get("regions", "us")
            markets = arguments.get("markets", "h2h,spreads,totals")
            odds_format = arguments.get("odds_format", "american")
            
            event_data = await self.api_client.get_event_odds(
                event_id=event_id,
                sport="americanfootball_nfl",
                regions=regions,
                markets=markets,
                odds_format=odds_format,
            )
            
            if event_data:
                event = OddsEvent(**event_data)
                response = EventOddsResponse(event=event)
            else:
                response = EventOddsResponse(event=None)
            
            return [TextContent(type="text", text=json.dumps(response.model_dump(), indent=2))]
        except TheOddsAPIError as e:
            error_response = {"error": str(e), "event_id": arguments.get("event_id")}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
    
    async def handle_get_historical_odds(
        self,
        arguments: Dict[str, Any],
    ) -> List[TextContent]:
        """Handle get historical odds tool call."""
        try:
            event_ids = arguments.get("event_ids")
            commence_time_from = arguments.get("commence_time_from")
            commence_time_to = arguments.get("commence_time_to")
            regions = arguments.get("regions", "us")
            markets = arguments.get("markets", "h2h,spreads,totals")
            
            events = await self.api_client.get_historical_odds(
                sport="americanfootball_nfl",
                event_ids=event_ids,
                commence_time_from=commence_time_from,
                commence_time_to=commence_time_to,
                regions=regions,
                markets=markets,
            )
            
            # Convert to OddsEvent models
            odds_events = []
            for event in events:
                try:
                    odds_events.append(OddsEvent(**event))
                except Exception:
                    continue
            
            response = HistoricalOddsResponse(events=odds_events, count=len(odds_events))
            return [TextContent(type="text", text=json.dumps(response.model_dump(), indent=2))]
        except TheOddsAPIError as e:
            error_response = {"error": str(e)}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
    
    async def handle_compare_sportsbooks(
        self,
        arguments: Dict[str, Any],
    ) -> List[TextContent]:
        """Handle compare sportsbooks tool call."""
        try:
            event_id = arguments["event_id"]
            market = arguments.get("market", "h2h")
            
            # Get event odds
            event_data = await self.api_client.get_event_odds(
                event_id=event_id,
                sport="americanfootball_nfl",
                regions="us",
                markets=market,
            )
            
            if not event_data:
                error_response = {"error": "Event not found", "event_id": event_id}
                return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
            
            event = OddsEvent(**event_data)
            
            # Build comparison
            comparison = {
                "event_id": event_id,
                "market": market,
                "home_team": event.home_team,
                "away_team": event.away_team,
                "home_odds": [],
                "away_odds": [],
                "spread_odds": [],
                "total_odds": [],
            }
            
            for bookmaker in event.bookmakers:
                for market_data in bookmaker.markets:
                    if market_data.key == market:
                        for outcome in market_data.outcomes:
                            if market == "h2h":
                                if outcome.name == event.home_team:
                                    comparison["home_odds"].append({
                                        "sportsbook": bookmaker.title,
                                        "odds": outcome.price,
                                    })
                                elif outcome.name == event.away_team:
                                    comparison["away_odds"].append({
                                        "sportsbook": bookmaker.title,
                                        "odds": outcome.price,
                                    })
                            elif market == "spreads":
                                if outcome.point and outcome.point < 0:  # Home team spread
                                    comparison["spread_odds"].append({
                                        "sportsbook": bookmaker.title,
                                        "spread": outcome.point,
                                        "odds": outcome.price,
                                    })
                                elif outcome.point and outcome.point > 0:  # Away team spread
                                    comparison["spread_odds"].append({
                                        "sportsbook": bookmaker.title,
                                        "spread": outcome.point,
                                        "odds": outcome.price,
                                    })
                            elif market == "totals":
                                comparison["total_odds"].append({
                                    "sportsbook": bookmaker.title,
                                    "total": outcome.point,
                                    "over_odds": outcome.price if outcome.name == "Over" else None,
                                    "under_odds": outcome.price if outcome.name == "Under" else None,
                                })
            
            response = SportsbookComparison(**comparison)
            return [TextContent(type="text", text=json.dumps(response.model_dump(), indent=2))]
        except TheOddsAPIError as e:
            error_response = {"error": str(e), "event_id": arguments.get("event_id")}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
    
    async def handle_get_best_lines(
        self,
        arguments: Dict[str, Any],
    ) -> List[TextContent]:
        """Handle get best lines tool call."""
        try:
            event_id = arguments["event_id"]
            market = arguments.get("market", "h2h")
            
            # Get event odds
            event_data = await self.api_client.get_event_odds(
                event_id=event_id,
                sport="americanfootball_nfl",
                regions="us",
                markets=market,
            )
            
            if not event_data:
                error_response = {"error": "Event not found", "event_id": event_id}
                return [TextContent(type="text", text=json.dumps(error_response, indent=2))]
            
            event = OddsEvent(**event_data)
            
            # Find best lines
            best_lines = {
                "event_id": event_id,
                "home_team": event.home_team,
                "away_team": event.away_team,
                "best_home_odds": None,
                "best_away_odds": None,
                "best_spread": None,
                "best_total": None,
            }
            
            # Helper to convert American odds to implied probability
            def american_to_probability(odds: Optional[float]) -> float:
                if odds is None:
                    return 0.0
                if odds > 0:
                    return 100 / (odds + 100)
                else:
                    return abs(odds) / (abs(odds) + 100)
            
            # Find best odds for each market
            for bookmaker in event.bookmakers:
                for market_data in bookmaker.markets:
                    if market_data.key == "h2h":
                        for outcome in market_data.outcomes:
                            if outcome.name == event.home_team and outcome.price:
                                if (best_lines["best_home_odds"] is None or
                                    outcome.price > best_lines["best_home_odds"].get("odds", 0)):
                                    best_lines["best_home_odds"] = {
                                        "sportsbook": bookmaker.title,
                                        "odds": outcome.price,
                                        "implied_probability": american_to_probability(outcome.price),
                                    }
                            elif outcome.name == event.away_team and outcome.price:
                                if (best_lines["best_away_odds"] is None or
                                    outcome.price > best_lines["best_away_odds"].get("odds", 0)):
                                    best_lines["best_away_odds"] = {
                                        "sportsbook": bookmaker.title,
                                        "odds": outcome.price,
                                        "implied_probability": american_to_probability(outcome.price),
                                    }
                    elif market_data.key == "spreads":
                        for outcome in market_data.outcomes:
                            if outcome.point and outcome.price:
                                if (best_lines["best_spread"] is None or
                                    abs(outcome.point) < abs(best_lines["best_spread"].get("spread", 999))):
                                    best_lines["best_spread"] = {
                                        "sportsbook": bookmaker.title,
                                        "spread": outcome.point,
                                        "odds": outcome.price,
                                    }
                    elif market_data.key == "totals":
                        for outcome in market_data.outcomes:
                            if outcome.point and outcome.price:
                                if (best_lines["best_total"] is None or
                                    abs(outcome.price) > abs(best_lines["best_total"].get("odds", 0))):
                                    best_lines["best_total"] = {
                                        "sportsbook": bookmaker.title,
                                        "total": outcome.point,
                                        "odds": outcome.price,
                                    }
            
            response = BestLinesResponse(**best_lines)
            return [TextContent(type="text", text=json.dumps(response.model_dump(), indent=2))]
        except TheOddsAPIError as e:
            error_response = {"error": str(e), "event_id": arguments.get("event_id")}
            return [TextContent(type="text", text=json.dumps(error_response, indent=2))]

