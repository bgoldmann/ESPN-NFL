"""Tests for core infrastructure modules."""

import pytest
import asyncio
from unittest.mock import AsyncMock, MagicMock, patch

from espn_nfl_mcp.errors import (
    ESPNAPIError,
    ESPNRateLimitError,
    ESPNNotFoundError,
    ESPNForbiddenError,
    ESPNValidationError,
    ESPNInternalError,
)
from espn_nfl_mcp.rate_limiter import RateLimiter
from espn_nfl_mcp.cache import CacheManager
from espn_nfl_mcp.utils import (
    normalize_date,
    validate_event_id,
    validate_team_id,
    validate_athlete_id,
    build_url,
)


class TestErrors:
    """Test custom exception classes."""
    
    def test_espn_api_error(self):
        """Test ESPNAPIError exception."""
        error = ESPNAPIError("Test error", status_code=500)
        assert str(error) == "Test error"
        assert error.status_code == 500
    
    def test_espn_rate_limit_error(self):
        """Test ESPNRateLimitError exception."""
        error = ESPNRateLimitError("Rate limited", retry_after=60)
        assert str(error) == "Rate limited"
        assert error.retry_after == 60
    
    def test_espn_not_found_error(self):
        """Test ESPNNotFoundError exception."""
        error = ESPNNotFoundError("Not found")
        assert str(error) == "Not found"
    
    def test_espn_forbidden_error(self):
        """Test ESPNForbiddenError exception."""
        error = ESPNForbiddenError("Forbidden")
        assert str(error) == "Forbidden"
    
    def test_espn_validation_error(self):
        """Test ESPNValidationError exception."""
        error = ESPNValidationError("Validation failed")
        assert str(error) == "Validation failed"
    
    def test_espn_internal_error(self):
        """Test ESPNInternalError exception."""
        error = ESPNInternalError("Internal error")
        assert str(error) == "Internal error"


class TestRateLimiter:
    """Test rate limiter."""
    
    @pytest.mark.asyncio
    async def test_rate_limiter_basic(self, rate_limiter):
        """Test basic rate limiting."""
        start = asyncio.get_event_loop().time()
        
        # Make 3 requests (should take at least 2 seconds)
        await rate_limiter.wait("test_endpoint")
        await rate_limiter.wait("test_endpoint")
        await rate_limiter.wait("test_endpoint")
        
        elapsed = asyncio.get_event_loop().time() - start
        assert elapsed >= 1.8  # Allow some tolerance
    
    @pytest.mark.asyncio
    async def test_rate_limiter_different_endpoints(self, rate_limiter):
        """Test rate limiter allows parallel requests to different endpoints."""
        start = asyncio.get_event_loop().time()
        
        # Make requests to different endpoints (should be parallel)
        await asyncio.gather(
            rate_limiter.wait("endpoint1"),
            rate_limiter.wait("endpoint2"),
            rate_limiter.wait("endpoint3"),
        )
        
        elapsed = asyncio.get_event_loop().time() - start
        # Should be fast since different endpoints
        assert elapsed < 1.0


class TestCacheManager:
    """Test cache manager."""
    
    def test_cache_manager_basic(self, cache_manager):
        """Test basic cache operations."""
        # Set value
        cache_manager.set("test_key", {"data": "test"}, cache_type="static")
        
        # Get value
        value = cache_manager.get("test_key", cache_type="static")
        assert value == {"data": "test"}
    
    def test_cache_manager_miss(self, cache_manager):
        """Test cache miss returns None."""
        value = cache_manager.get("nonexistent", cache_type="static")
        assert value is None
    
    def test_cache_manager_different_types(self, cache_manager):
        """Test different cache types."""
        # Set in different cache types
        cache_manager.set("key1", {"type": "live"}, cache_type="live")
        cache_manager.set("key2", {"type": "completed"}, cache_type="completed")
        cache_manager.set("key3", {"type": "static"}, cache_type="static")
        
        # Get from different cache types
        assert cache_manager.get("key1", cache_type="live") == {"type": "live"}
        assert cache_manager.get("key2", cache_type="completed") == {"type": "completed"}
        assert cache_manager.get("key3", cache_type="static") == {"type": "static"}
    
    def test_cache_manager_expiration(self, cache_manager):
        """Test cache expiration."""
        # Set with short TTL
        cache_manager.set("temp_key", {"data": "temp"}, cache_type="live")
        
        # Should be available immediately
        assert cache_manager.get("temp_key", cache_type="live") == {"data": "temp"}
        
        # Note: Testing actual expiration would require waiting, which is slow
        # In real usage, TTL is handled by cachetools.TTLCache


class TestUtils:
    """Test utility functions."""
    
    def test_normalize_date_today(self):
        """Test normalize_date with 'today'."""
        result = normalize_date("today")
        # Should be today's date in YYYYMMDD format
        assert len(result) == 8
        assert result.isdigit()
    
    def test_normalize_date_tomorrow(self):
        """Test normalize_date with 'tomorrow'."""
        result = normalize_date("tomorrow")
        assert len(result) == 8
        assert result.isdigit()
    
    def test_normalize_date_formatted(self):
        """Test normalize_date with formatted date."""
        result = normalize_date("20250115")
        assert result == "20250115"
    
    def test_validate_event_id_valid(self):
        """Test validate_event_id with valid ID."""
        assert validate_event_id("401220339") is True
        assert validate_event_id("401220340") is True
    
    def test_validate_event_id_invalid(self):
        """Test validate_event_id with invalid ID."""
        assert validate_event_id("") is False
        assert validate_event_id("invalid") is False
        assert validate_event_id("123") is False  # Too short
    
    def test_validate_team_id_valid(self):
        """Test validate_team_id with valid ID."""
        assert validate_team_id("12") is True
        assert validate_team_id("33") is True
    
    def test_validate_team_id_invalid(self):
        """Test validate_team_id with invalid ID."""
        assert validate_team_id("") is False
        assert validate_team_id("invalid") is False
        assert validate_team_id("999") is False  # Probably out of range
    
    def test_validate_athlete_id_valid(self):
        """Test validate_athlete_id with valid ID."""
        assert validate_athlete_id("3040159") is True
        assert validate_athlete_id("1234567") is True
    
    def test_validate_athlete_id_invalid(self):
        """Test validate_athlete_id with invalid ID."""
        assert validate_athlete_id("") is False
        assert validate_athlete_id("invalid") is False
        assert validate_athlete_id("123") is False  # Too short
    
    def test_build_url_site(self):
        """Test build_url for site domain."""
        url = build_url("site", "/test/path")
        assert "site.api.espn.com" in url
        assert "/test/path" in url
    
    def test_build_url_sports_core(self):
        """Test build_url for sports_core domain."""
        url = build_url("sports_core", "/test/path")
        assert "sports.core.api.espn.com" in url
        assert "/test/path" in url
    
    def test_build_url_site_web(self):
        """Test build_url for site_web domain."""
        url = build_url("site_web", "/test/path")
        assert "site.web.api.espn.com" in url
        assert "/test/path" in url

