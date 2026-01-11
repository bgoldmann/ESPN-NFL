"""Tests for base API client."""

import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from httpx import Response, RequestError

from espn_nfl_mcp.api.base import ESPNAPIClient
from espn_nfl_mcp.errors import (
    ESPNAPIError,
    ESPNRateLimitError,
    ESPNNotFoundError,
    ESPNForbiddenError,
)
from espn_nfl_mcp.rate_limiter import RateLimiter


@pytest.fixture
def rate_limiter():
    """Fixture for rate limiter."""
    return RateLimiter(requests_per_second=1.0)


@pytest.fixture
async def api_client(rate_limiter):
    """Fixture for ESPN API client."""
    client = ESPNAPIClient(rate_limiter=rate_limiter)
    yield client
    await client.close()


@pytest.mark.asyncio
async def test_get_success(api_client, rate_limiter):
    """Test successful GET request."""
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"data": "test"}
    mock_response.raise_for_status = MagicMock()
    
    with patch("httpx.AsyncClient.get", new_callable=AsyncMock) as mock_get:
        mock_get.return_value = mock_response
        
        result = await api_client.get("https://site.api.espn.com/test")
        
        assert result == {"data": "test"}
        mock_get.assert_called_once()


@pytest.mark.asyncio
async def test_get_not_found(api_client, rate_limiter):
    """Test 404 Not Found handling."""
    mock_response = MagicMock()
    mock_response.status_code = 404
    mock_response.raise_for_status.side_effect = Response(404)
    
    with patch("httpx.AsyncClient.get", new_callable=AsyncMock) as mock_get:
        mock_get.return_value = mock_response
        
        with pytest.raises(ESPNNotFoundError):
            await api_client.get("https://site.api.espn.com/test")


@pytest.mark.asyncio
async def test_get_forbidden(api_client, rate_limiter):
    """Test 403 Forbidden handling."""
    mock_response = MagicMock()
    mock_response.status_code = 403
    mock_response.raise_for_status.side_effect = Response(403)
    
    with patch("httpx.AsyncClient.get", new_callable=AsyncMock) as mock_get:
        mock_get.return_value = mock_response
        
        with pytest.raises(ESPNForbiddenError):
            await api_client.get("https://site.api.espn.com/test")


@pytest.mark.asyncio
async def test_get_rate_limit(api_client, rate_limiter):
    """Test 429 Rate Limit handling."""
    mock_response = MagicMock()
    mock_response.status_code = 429
    mock_response.headers = {"Retry-After": "60"}
    mock_response.raise_for_status.side_effect = Response(429)
    
    with patch("httpx.AsyncClient.get", new_callable=AsyncMock) as mock_get:
        mock_get.return_value = mock_response
        
        with pytest.raises(ESPNRateLimitError) as exc_info:
            await api_client.get("https://site.api.espn.com/test")
        
        assert exc_info.value.retry_after == 60


@pytest.mark.asyncio
async def test_get_with_params(api_client, rate_limiter):
    """Test GET request with query parameters."""
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"data": "test"}
    mock_response.raise_for_status = MagicMock()
    
    with patch("httpx.AsyncClient.get", new_callable=AsyncMock) as mock_get:
        mock_get.return_value = mock_response
        
        params = {"key": "value", "limit": 10}
        await api_client.get("https://site.api.espn.com/test", params=params)
        
        # Verify params were passed
        call_args = mock_get.call_args
        assert call_args[1]["params"] == params


@pytest.mark.asyncio
async def test_get_with_retry(api_client, rate_limiter):
    """Test GET request with retry on transient error."""
    mock_response_success = MagicMock()
    mock_response_success.status_code = 200
    mock_response_success.json.return_value = {"data": "test"}
    mock_response_success.raise_for_status = MagicMock()
    
    mock_response_error = MagicMock()
    mock_response_error.status_code = 500
    mock_response_error.raise_for_status.side_effect = Response(500)
    
    with patch("httpx.AsyncClient.get", new_callable=AsyncMock) as mock_get:
        # First call fails, second succeeds
        mock_get.side_effect = [
            mock_response_error,
            mock_response_success,
        ]
        
        result = await api_client.get("https://site.api.espn.com/test")
        
        assert result == {"data": "test"}
        assert mock_get.call_count == 2

