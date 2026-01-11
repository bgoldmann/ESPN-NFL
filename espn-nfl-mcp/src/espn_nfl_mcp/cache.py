"""Cache manager with TTL-based caching."""

from typing import Optional, Any
from cachetools import TTLCache


class CacheManager:
    """Cache manager with TTL-based caching for different data types."""
    
    def __init__(self, max_size: int = 500):
        """
        Initialize cache manager.
        
        Args:
            max_size: Maximum number of entries per cache (default: 500)
        """
        # Live games: 30 seconds
        self.live_cache = TTLCache(maxsize=max_size, ttl=30)
        # Completed games: 5 minutes
        self.completed_cache = TTLCache(maxsize=max_size, ttl=300)
        # Static data: 1 hour
        self.static_cache = TTLCache(maxsize=max_size, ttl=3600)
    
    def get_cache_for_type(self, cache_type: str) -> TTLCache:
        """
        Get appropriate cache based on data type.
        
        Args:
            cache_type: Cache type ('live', 'completed', or 'static')
        
        Returns:
            TTLCache instance
        """
        if cache_type == "live":
            return self.live_cache
        elif cache_type == "completed":
            return self.completed_cache
        else:
            return self.static_cache
    
    def get(self, key: str, cache_type: str = "static") -> Optional[Any]:
        """
        Get value from cache.
        
        Args:
            key: Cache key
            cache_type: Cache type ('live', 'completed', or 'static')
        
        Returns:
            Cached value or None if not found
        """
        cache = self.get_cache_for_type(cache_type)
        return cache.get(key)
    
    def set(self, key: str, value: Any, cache_type: str = "static") -> None:
        """
        Set value in cache.
        
        Args:
            key: Cache key
            value: Value to cache
            cache_type: Cache type ('live', 'completed', or 'static')
        """
        cache = self.get_cache_for_type(cache_type)
        cache[key] = value
    
    def clear(self, cache_type: str | None = None) -> None:
        """
        Clear cache(s).
        
        Args:
            cache_type: Cache type to clear, or None to clear all caches
        """
        if cache_type is None:
            self.live_cache.clear()
            self.completed_cache.clear()
            self.static_cache.clear()
        else:
            cache = self.get_cache_for_type(cache_type)
            cache.clear()

