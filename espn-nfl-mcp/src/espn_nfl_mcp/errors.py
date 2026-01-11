"""Custom exception classes for ESPN API errors."""


class ESPNAPIError(Exception):
    """Base exception for ESPN API errors."""
    
    def __init__(self, message: str, status_code: int | None = None):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)


class ESPNRateLimitError(ESPNAPIError):
    """Raised when ESPN API rate limit is exceeded."""
    
    def __init__(self, message: str = "Rate limit exceeded"):
        super().__init__(message, status_code=429)


class ESPNNotFoundError(ESPNAPIError):
    """Raised when ESPN API resource is not found."""
    
    def __init__(self, message: str = "Resource not found"):
        super().__init__(message, status_code=404)


class ESPNForbiddenError(ESPNAPIError):
    """Raised when ESPN API access is forbidden."""
    
    def __init__(self, message: str = "Access forbidden"):
        super().__init__(message, status_code=403)


class ESPNValidationError(ESPNAPIError):
    """Raised when input validation fails."""
    
    def __init__(self, message: str, field: str | None = None):
        self.field = field
        super().__init__(message, status_code=None)


class ESPNUnstableEndpointError(ESPNAPIError):
    """Raised when an unstable/experimental endpoint fails."""
    
    def __init__(self, message: str = "Unstable endpoint unavailable"):
        super().__init__(message, status_code=None)

