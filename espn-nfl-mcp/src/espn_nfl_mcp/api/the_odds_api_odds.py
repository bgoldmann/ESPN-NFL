"""The Odds API odds client."""

from typing import Optional, Dict, Any
from espn_nfl_mcp.api.the_odds_api_base import TheOddsAPIClient


class TheOddsAPIOddsAPI:
    """The Odds API odds client."""
    
    SPORT_KEY = "americanfootball_nfl"
    
    def __init__(self, api_client: TheOddsAPIClient):
        """
        Initialize odds API client.
        
        Args:
            api_client: The Odds API client instance
        """
        self.api_client = api_client
    
    async def get_nfl_odds(
        self,
        regions: str = "us",
        markets: str = "h2h,spreads,totals",
        odds_format: str = "american",
        date_format: str = "iso",
    ) -> list[Dict[str, Any]]:
        """
        Get current NFL odds from multiple sportsbooks.
        
        Args:
            regions: Comma-separated regions (us, uk, au, eu)
            markets: Comma-separated markets (h2h, spreads, totals)
            odds_format: american or decimal
            date_format: iso or unix
        
        Returns:
            List of games with odds from multiple sportsbooks
        
        Raises:
            ESPNAPIError: If API request fails
        """
        endpoint = f"/v4/sports/{self.SPORT_KEY}/odds/"
        params = {
            "regions": regions,
            "markets": markets,
            "oddsFormat": odds_format,
            "dateFormat": date_format,
        }
        
        response = await self.api_client.get(endpoint, params=params)
        
        # Response is a list of events
        if isinstance(response, list):
            return response
        elif isinstance(response, dict) and "events" in response:
            return response["events"]
        else:
            return []
    
    async def get_event_odds(
        self,
        event_id: str,
        regions: str = "us",
        markets: str = "h2h,spreads,totals",
        odds_format: str = "american",
    ) -> Dict[str, Any]:
        """
        Get odds for a specific NFL game/event.
        
        Args:
            event_id: Event ID from odds response
            regions: Comma-separated regions
            markets: Comma-separated markets
            odds_format: american or decimal
        
        Returns:
            Event odds data
        
        Raises:
            ESPNAPIError: If API request fails
        """
        endpoint = f"/v4/sports/{self.SPORT_KEY}/events/{event_id}/odds/"
        params = {
            "regions": regions,
            "markets": markets,
            "oddsFormat": odds_format,
        }
        
        response = await self.api_client.get(endpoint, params=params)
        return response
    
    async def get_historical_odds(
        self,
        event_ids: Optional[str] = None,
        commence_time_from: Optional[str] = None,
        commence_time_to: Optional[str] = None,
        regions: str = "us",
        markets: str = "h2h,spreads,totals",
        odds_format: str = "american",
    ) -> list[Dict[str, Any]]:
        """
        Get historical odds for completed games.
        
        Args:
            event_ids: Comma-separated event IDs
            commence_time_from: ISO 8601 timestamp
            commence_time_to: ISO 8601 timestamp
            regions: Comma-separated regions
            markets: Comma-separated markets
            odds_format: american or decimal
        
        Returns:
            List of historical odds data
        
        Raises:
            ESPNAPIError: If API request fails
        """
        endpoint = f"/v4/historical/sports/{self.SPORT_KEY}/odds/"
        params = {
            "regions": regions,
            "markets": markets,
            "oddsFormat": odds_format,
        }
        
        if event_ids:
            params["eventIds"] = event_ids
        if commence_time_from:
            params["commenceTimeFrom"] = commence_time_from
        if commence_time_to:
            params["commenceTimeTo"] = commence_time_to
        
        response = await self.api_client.get(endpoint, params=params)
        
        # Response is a list of events
        if isinstance(response, list):
            return response
        elif isinstance(response, dict) and "events" in response:
            return response["events"]
        else:
            return []
    
    def extract_odds(self, events: list[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Extract and organize odds data.
        
        Args:
            events: List of event odds from API
        
        Returns:
            Organized odds dictionary
        """
        games = []
        
        for event in events:
            if not isinstance(event, dict):
                continue
            
            event_id = event.get("id", "")
            sport_key = event.get("sport_key", "")
            sport_title = event.get("sport_title", "")
            commence_time = event.get("commence_time", "")
            home_team = event.get("home_team", "")
            away_team = event.get("away_team", "")
            
            bookmakers = event.get("bookmakers", [])
            if not isinstance(bookmakers, list):
                bookmakers = []
            
            bookmaker_odds = []
            for bookmaker in bookmakers:
                if not isinstance(bookmaker, dict):
                    continue
                
                bookmaker_key = bookmaker.get("key", "")
                bookmaker_title = bookmaker.get("title", "")
                last_update = bookmaker.get("last_update", "")
                
                markets = bookmaker.get("markets", [])
                if not isinstance(markets, list):
                    markets = []
                
                market_data = {}
                for market in markets:
                    if not isinstance(market, dict):
                        continue
                    
                    market_key = market.get("key", "")
                    market_last_update = market.get("last_update", "")
                    
                    outcomes = market.get("outcomes", [])
                    if not isinstance(outcomes, list):
                        outcomes = []
                    
                    market_data[market_key] = {
                        "last_update": market_last_update,
                        "outcomes": outcomes,
                    }
                
                bookmaker_odds.append({
                    "key": bookmaker_key,
                    "title": bookmaker_title,
                    "last_update": last_update,
                    "markets": market_data,
                })
            
            games.append({
                "event_id": event_id,
                "sport_key": sport_key,
                "sport_title": sport_title,
                "commence_time": commence_time,
                "home_team": home_team,
                "away_team": away_team,
                "bookmakers": bookmaker_odds,
            })
        
        return {
            "count": len(games),
            "games": games,
        }
    
    def compare_sportsbooks(
        self, event: Dict[str, Any], market: str = "h2h"
    ) -> Dict[str, Any]:
        """
        Compare odds across sportsbooks for a specific market.
        
        Args:
            event: Event data with bookmakers
            market: Market type (h2h, spreads, totals)
        
        Returns:
            Comparison of odds across sportsbooks
        """
        bookmakers = event.get("bookmakers", [])
        if not isinstance(bookmakers, list):
            return {"market": market, "comparisons": []}
        
        comparisons = []
        
        for bookmaker in bookmakers:
            if not isinstance(bookmaker, dict):
                continue
            
            bookmaker_key = bookmaker.get("key", "")
            bookmaker_title = bookmaker.get("title", "")
            markets_data = bookmaker.get("markets", [])
            
            if not isinstance(markets_data, list):
                continue
            
            for market_data in markets_data:
                if not isinstance(market_data, dict):
                    continue
                
                if market_data.get("key") == market:
                    outcomes = market_data.get("outcomes", [])
                    if isinstance(outcomes, list):
                        comparisons.append({
                            "sportsbook": bookmaker_title,
                            "sportsbook_key": bookmaker_key,
                            "outcomes": outcomes,
                            "last_update": market_data.get("last_update", ""),
                        })
        
        return {
            "market": market,
            "event_id": event.get("id", ""),
            "home_team": event.get("home_team", ""),
            "away_team": event.get("away_team", ""),
            "comparisons": comparisons,
        }
    
    def get_best_lines(
        self, event: Dict[str, Any], market: str = "h2h"
    ) -> Dict[str, Any]:
        """
        Find best odds (highest value) for each outcome across sportsbooks.
        
        Args:
            event: Event data with bookmakers
            market: Market type (h2h, spreads, totals)
        
        Returns:
            Best odds for each outcome
        """
        bookmakers = event.get("bookmakers", [])
        if not isinstance(bookmakers, list):
            return {"market": market, "best_lines": {}}
        
        # Track best odds for each outcome
        best_lines = {}
        
        for bookmaker in bookmakers:
            if not isinstance(bookmaker, dict):
                continue
            
            bookmaker_key = bookmaker.get("key", "")
            bookmaker_title = bookmaker.get("title", "")
            markets_data = bookmaker.get("markets", [])
            
            if not isinstance(markets_data, list):
                continue
            
            for market_data in markets_data:
                if not isinstance(market_data, dict):
                    continue
                
                if market_data.get("key") == market:
                    outcomes = market_data.get("outcomes", [])
                    if not isinstance(outcomes, list):
                        continue
                    
                    for outcome in outcomes:
                        if not isinstance(outcome, dict):
                            continue
                        
                        outcome_name = outcome.get("name", "")
                        price = outcome.get("price")
                        point = outcome.get("point")  # For spreads/totals
                        
                        if outcome_name:
                            # Convert American odds to implied probability for comparison
                            # Higher price (for positive) or less negative (for negative) = better
                            if price is not None:
                                # For positive odds, higher is better
                                # For negative odds, less negative is better
                                if outcome_name not in best_lines:
                                    best_lines[outcome_name] = {
                                        "name": outcome_name,
                                        "price": price,
                                        "point": point,
                                        "sportsbook": bookmaker_title,
                                        "sportsbook_key": bookmaker_key,
                                    }
                                else:
                                    # Compare: positive odds - higher is better
                                    # Negative odds - less negative is better
                                    current_best = best_lines[outcome_name]["price"]
                                    if price > current_best or (
                                        price < 0 and current_best < 0 and price > current_best
                                    ):
                                        best_lines[outcome_name] = {
                                            "name": outcome_name,
                                            "price": price,
                                            "point": point,
                                            "sportsbook": bookmaker_title,
                                            "sportsbook_key": bookmaker_key,
                                        }
        
        return {
            "market": market,
            "event_id": event.get("id", ""),
            "home_team": event.get("home_team", ""),
            "away_team": event.get("away_team", ""),
            "best_lines": list(best_lines.values()),
        }

