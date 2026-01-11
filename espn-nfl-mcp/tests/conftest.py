"""Pytest configuration and fixtures."""

import pytest
from unittest.mock import AsyncMock, MagicMock

from espn_nfl_mcp.rate_limiter import RateLimiter
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.api.base import ESPNAPIClient


@pytest.fixture
def rate_limiter():
    """Fixture for rate limiter."""
    return RateLimiter(requests_per_second=1.0)


@pytest.fixture
def cache_manager():
    """Fixture for cache manager."""
    return CacheManager(max_size=100)


@pytest.fixture
async def api_client(rate_limiter):
    """Fixture for ESPN API client."""
    async with ESPNAPIClient(rate_limiter=rate_limiter) as client:
        yield client


@pytest.fixture
def mock_espn_response():
    """Fixture for mocked ESPN API responses."""
    def _create_response(data: dict, status_code: int = 200):
        mock_response = MagicMock()
        mock_response.status_code = status_code
        mock_response.json.return_value = data
        mock_response.raise_for_status = MagicMock()
        return mock_response
    return _create_response

