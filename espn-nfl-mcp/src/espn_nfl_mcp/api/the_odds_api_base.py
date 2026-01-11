"""The Odds API base client."""

import os
from typing import Optional, Dict, Any
import httpx
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type

from espn_nfl_mcp.errors import ESPNAPIError, ESPNRateLimitError
from espn_nfl_mcp.rate_limiter import RateLimiter


class TheOddsAPIClient:
    """Base client for The Odds API."""
    
    BASE_URL = "https://api.the-odds-api.com"
    VERSION = "v4"
    
    def __init__(self, api_key: Optional[str] = None, rate_limiter: Optional[RateLimiter] = None):
        """
        Initialize The Odds API client.
        
        Args:
            api_key: The Odds API key (or from THE_ODDS_API_KEY env var)
            rate_limiter: Optional rate limiter instance
        """
        self.api_key = api_key or os.getenv("THE_ODDS_API_KEY")
        if not self.api_key:
            raise ValueError(
                "The Odds API key is required. Set THE_ODDS_API_KEY environment variable "
                "or pass api_key parameter."
            )
        
        self.rate_limiter = rate_limiter or RateLimiter()
        self.client = httpx.AsyncClient(
            timeout=30.0,
            headers={
                "User-Agent": "ESPN-NFL-MCP/1.0",
            },
        )
    
    async def close(self):
        """Close the HTTP client."""
        await self.client.aclose()
    
    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
        retry=retry_if_exception_type((httpx.HTTPError, ESPNAPIError)),
    )
    async def get(
        self,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """
        Make GET request to The Odds API.
        
        Args:
            endpoint: API endpoint (e.g., "/v4/sports/")
            params: Query parameters
        
        Returns:
            JSON response as dictionary
        
        Raises:
            ESPNAPIError: If API request fails
            ESPNRateLimitError: If rate limit exceeded
        """
        if params is None:
            params = {}
        
        # Add API key to params
        params["apiKey"] = self.api_key
        
        # Build full URL
        url = f"{self.BASE_URL}{endpoint}"
        
        # Rate limiting
        await self.rate_limiter.wait(f"the_odds_api_{endpoint}")
        
        try:
            response = await self.client.get(url, params=params)
            
            # Check for rate limit
            if response.status_code == 429:
                raise ESPNRateLimitError(
                    "The Odds API rate limit exceeded. Please wait before retrying."
                )
            
            # Check for authentication errors
            if response.status_code == 401:
                raise ESPNAPIError(
                    "The Odds API authentication failed. Check your API key.",
                    status_code=401,
                )
            
            # Check for other errors
            if response.status_code >= 400:
                error_msg = f"The Odds API error: {response.status_code}"
                try:
                    error_data = response.json()
                    if "message" in error_data:
                        error_msg = error_data["message"]
                except Exception:
                    pass
                raise ESPNAPIError(error_msg, status_code=response.status_code)
            
            return response.json()
        
        except httpx.HTTPError as e:
            raise ESPNAPIError(f"HTTP error: {str(e)}")
        except httpx.TimeoutException:
            raise ESPNAPIError("Request timeout")
        except Exception as e:
            if isinstance(e, (ESPNAPIError, ESPNRateLimitError)):
                raise
            raise ESPNAPIError(f"Unexpected error: {str(e)}")

