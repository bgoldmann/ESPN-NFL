"""The Odds API client for fetching betting odds from multiple sportsbooks."""

import os
from typing import Optional, Dict, Any, List
from datetime import datetime
import httpx
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type

from espn_nfl_mcp.errors import ESPNAPIError
from espn_nfl_mcp.rate_limiter import RateLimiter
from espn_nfl_mcp.cache import CacheManager


class TheOddsAPIError(Exception):
    """Base exception for The Odds API errors."""
    pass


class TheOddsAPIClient:
    """Client for The Odds API (the-odds-api.com)."""
    
    BASE_URL = "https://api.the-odds-api.com"
    API_VERSION = "v4"
    
    def __init__(
        self,
        api_key: Optional[str] = None,
        rate_limiter: Optional[RateLimiter] = None,
        cache_manager: Optional[CacheManager] = None,
    ):
        """
        Initialize The Odds API client.
        
        Args:
            api_key: The Odds API key (or from THE_ODDS_API_KEY env var)
            rate_limiter: Optional rate limiter instance
            cache_manager: Optional cache manager instance
        """
        self.api_key = api_key or os.getenv("THE_ODDS_API_KEY")
        if not self.api_key:
            raise ValueError(
                "The Odds API key is required. Set THE_ODDS_API_KEY environment variable "
                "or pass api_key parameter."
            )
        
        self.rate_limiter = rate_limiter or RateLimiter()
        self.cache_manager = cache_manager or CacheManager()
        
        # Create HTTP client with timeout
        self.client = httpx.AsyncClient(
            timeout=httpx.Timeout(30.0),
            headers={
                "User-Agent": "ESPN-NFL-MCP/1.0",
            },
        )
    
    async def _get(
        self,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
        use_cache: bool = True,
        cache_ttl: int = 300,  # 5 minutes default
    ) -> Dict[str, Any]:
        """
        Make GET request to The Odds API.
        
        Args:
            endpoint: API endpoint path
            params: Query parameters
            use_cache: Whether to use cache
            cache_ttl: Cache TTL in seconds
        
        Returns:
            JSON response as dictionary
        
        Raises:
            TheOddsAPIError: If API request fails
        """
        # Add API key to params
        if params is None:
            params = {}
        params["apiKey"] = self.api_key
        
        # Build URL
        url = f"{self.BASE_URL}/{self.API_VERSION}/{endpoint.lstrip('/')}"
        
        # Check cache
        cache_key = f"odds_api:{endpoint}:{str(sorted(params.items()))}"
        if use_cache:
            cached = self.cache_manager.get(cache_key)
            if cached is not None:
                return cached
        
        # Rate limit
        await self.rate_limiter.acquire(endpoint)
        
        try:
            response = await self.client.get(url, params=params)
            
            # Check for API errors
            if response.status_code == 401:
                raise TheOddsAPIError("Invalid API key")
            elif response.status_code == 403:
                raise TheOddsAPIError("API access forbidden (check subscription)")
            elif response.status_code == 429:
                raise TheOddsAPIError("Rate limit exceeded")
            elif response.status_code >= 500:
                raise TheOddsAPIError(f"API server error: {response.status_code}")
            
            response.raise_for_status()
            data = response.json()
            
            # Cache response
            if use_cache:
                self.cache_manager.set(cache_key, data, cache_type="static", ttl=cache_ttl)
            
            return data
            
        except httpx.HTTPError as e:
            raise TheOddsAPIError(f"HTTP error: {str(e)}")
        except Exception as e:
            if isinstance(e, TheOddsAPIError):
                raise
            raise TheOddsAPIError(f"Unexpected error: {str(e)}")
    
    async def list_sports(self) -> List[Dict[str, Any]]:
        """
        Get list of available sports.
        
        Returns:
            List of sports with keys, titles, and metadata
        """
        response = await self._get("sports/", use_cache=True, cache_ttl=3600)  # 1 hour cache
        return response if isinstance(response, list) else []
    
    async def get_odds(
        self,
        sport: str = "americanfootball_nfl",
        regions: str = "us",
        markets: str = "h2h,spreads,totals",
        odds_format: str = "american",
        date_format: str = "iso",
    ) -> List[Dict[str, Any]]:
        """
        Get current odds for upcoming games.
        
        Args:
            sport: Sport key (default: americanfootball_nfl)
            regions: Comma-separated regions (us, uk, au, eu)
            markets: Comma-separated markets (h2h, spreads, totals)
            odds_format: american or decimal
            date_format: iso or unix
        
        Returns:
            List of games with odds from multiple sportsbooks
        """
        params = {
            "regions": regions,
            "markets": markets,
            "oddsFormat": odds_format,
            "dateFormat": date_format,
        }
        
        response = await self._get(
            f"sports/{sport}/odds/",
            params=params,
            use_cache=True,
            cache_ttl=300,  # 5 minutes for live odds
        )
        
        return response if isinstance(response, list) else []
    
    async def get_event_odds(
        self,
        event_id: str,
        sport: str = "americanfootball_nfl",
        regions: str = "us",
        markets: str = "h2h,spreads,totals",
        odds_format: str = "american",
    ) -> Dict[str, Any]:
        """
        Get odds for a specific event/game.
        
        Args:
            event_id: Event ID from odds response
            sport: Sport key (default: americanfootball_nfl)
            regions: Comma-separated regions
            markets: Comma-separated markets
            odds_format: american or decimal
        
        Returns:
            Event odds data
        """
        params = {
            "regions": regions,
            "markets": markets,
            "oddsFormat": odds_format,
        }
        
        response = await self._get(
            f"sports/{sport}/events/{event_id}/odds/",
            params=params,
            use_cache=True,
            cache_ttl=300,  # 5 minutes
        )
        
        return response if isinstance(response, dict) else {}
    
    async def get_historical_odds(
        self,
        sport: str = "americanfootball_nfl",
        event_ids: Optional[str] = None,
        commence_time_from: Optional[str] = None,
        commence_time_to: Optional[str] = None,
        regions: str = "us",
        markets: str = "h2h,spreads,totals",
        odds_format: str = "american",
    ) -> List[Dict[str, Any]]:
        """
        Get historical odds for completed games.
        
        Args:
            sport: Sport key (default: americanfootball_nfl)
            event_ids: Comma-separated event IDs
            commence_time_from: ISO 8601 timestamp (start)
            commence_time_to: ISO 8601 timestamp (end)
            regions: Comma-separated regions
            markets: Comma-separated markets
            odds_format: american or decimal
        
        Returns:
            List of historical odds data
        """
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
        
        response = await self._get(
            f"historical/sports/{sport}/odds/",
            params=params,
            use_cache=True,
            cache_ttl=3600,  # 1 hour for historical data
        )
        
        return response if isinstance(response, list) else []
    
    async def close(self):
        """Close HTTP client."""
        await self.client.aclose()

