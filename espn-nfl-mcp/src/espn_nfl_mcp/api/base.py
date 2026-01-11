"""Base ESPN API client with retry logic and rate limiting."""

from typing import Optional, Dict, Any
import httpx
from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    retry_if_exception_type,
)

from espn_nfl_mcp.errors import (
    ESPNAPIError,
    ESPNRateLimitError,
    ESPNForbiddenError,
    ESPNNotFoundError,
)
from espn_nfl_mcp.rate_limiter import RateLimiter


class ESPNAPIClient:
    """Base ESPN API client with retry logic and rate limiting."""
    
    def __init__(self, rate_limiter: RateLimiter, timeout: float = 10.0):
        """
        Initialize ESPN API client.
        
        Args:
            rate_limiter: Rate limiter instance
            timeout: Request timeout in seconds (default: 10.0)
        """
        self.rate_limiter = rate_limiter
        self.base_urls = {
            "site": "https://site.api.espn.com",
            "sports_core": "https://sports.core.api.espn.com",
            "site_web": "https://site.web.api.espn.com",
        }
        self.client = httpx.AsyncClient(timeout=timeout)
    
    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
        retry=retry_if_exception_type((httpx.HTTPStatusError, httpx.RequestError)),
    )
    async def get(
        self, url: str, params: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Make GET request with rate limiting and retry logic.
        
        Args:
            url: Full URL or relative path
            params: Query parameters
        
        Returns:
            JSON response as dictionary
        
        Raises:
            ESPNRateLimitError: If rate limit is exceeded
            ESPNForbiddenError: If access is forbidden
            ESPNNotFoundError: If resource is not found
            ESPNAPIError: For other API errors
        """
        # Wait for rate limit
        await self.rate_limiter.wait(url)
        
        try:
            response = await self.client.get(url, params=params)
            response.raise_for_status()
            return response.json()
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 429:
                raise ESPNRateLimitError("Rate limit exceeded")
            elif e.response.status_code == 403:
                raise ESPNForbiddenError("Access forbidden - possible IP ban")
            elif e.response.status_code == 404:
                raise ESPNNotFoundError(f"Resource not found: {url}")
            else:
                raise ESPNAPIError(
                    f"API error: {e.response.status_code}", status_code=e.response.status_code
                )
        except httpx.RequestError as e:
            raise ESPNAPIError(f"Request error: {str(e)}")
    
    async def close(self) -> None:
        """Close the HTTP client."""
        await self.client.aclose()
    
    async def __aenter__(self):
        """Async context manager entry."""
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit."""
        await self.close()

