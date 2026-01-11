"""Rate limiter enforcing 1 request per second per endpoint."""

from collections import defaultdict
from datetime import datetime
import asyncio
from typing import Dict


class RateLimiter:
    """Rate limiter enforcing configurable requests per second per endpoint."""
    
    def __init__(self, requests_per_second: float = 1.0):
        """
        Initialize rate limiter.
        
        Args:
            requests_per_second: Maximum requests per second (default: 1.0)
        """
        self.requests_per_second = requests_per_second
        self.min_interval = 1.0 / requests_per_second
        self.last_request_time: Dict[str, datetime] = defaultdict(lambda: datetime.min)
        self.locks: Dict[str, asyncio.Lock] = defaultdict(asyncio.Lock)
    
    async def wait(self, endpoint: str) -> None:
        """
        Wait if necessary to respect rate limit.
        
        Args:
            endpoint: Endpoint identifier (URL or endpoint name)
        """
        async with self.locks[endpoint]:
            now = datetime.now()
            last_request = self.last_request_time[endpoint]
            time_since_last = (now - last_request).total_seconds()
            
            if time_since_last < self.min_interval:
                wait_time = self.min_interval - time_since_last
                await asyncio.sleep(wait_time)
            
            self.last_request_time[endpoint] = datetime.now()

