"""Utility functions for common operations."""

from datetime import datetime, date
from typing import Optional
import re


def normalize_date(date_input: str) -> str:
    """
    Normalize date input to YYYYMMDD format.
    
    Args:
        date_input: Date string ('today', 'tomorrow', or YYYYMMDD format)
    
    Returns:
        Date string in YYYYMMDD format
    
    Raises:
        ValueError: If date format is invalid
    """
    date_input = date_input.lower().strip()
    
    if date_input == "today":
        return datetime.now().strftime("%Y%m%d")
    elif date_input == "tomorrow":
        tomorrow = datetime.now().replace(day=datetime.now().day + 1)
        return tomorrow.strftime("%Y%m%d")
    elif re.match(r"^\d{8}$", date_input):
        # Validate YYYYMMDD format
        try:
            datetime.strptime(date_input, "%Y%m%d")
            return date_input
        except ValueError:
            raise ValueError(f"Invalid date format: {date_input}")
    else:
        raise ValueError(
            f"Invalid date input: {date_input}. Expected 'today', 'tomorrow', or YYYYMMDD format"
        )


def validate_event_id(event_id: str) -> bool:
    """
    Validate ESPN event ID format.
    
    Args:
        event_id: Event ID string
    
    Returns:
        True if valid format
    """
    return bool(re.match(r"^\d+$", event_id))


def validate_team_id(team_id: str) -> bool:
    """
    Validate ESPN team ID format.
    
    Args:
        team_id: Team ID string
    
    Returns:
        True if valid format
    """
    return bool(re.match(r"^\d+$", team_id))


def validate_athlete_id(athlete_id: str) -> bool:
    """
    Validate ESPN athlete ID format.
    
    Args:
        athlete_id: Athlete ID string
    
    Returns:
        True if valid format
    """
    return bool(re.match(r"^\d+$", athlete_id))


def build_url(base_type: str, path: str) -> str:
    """
    Build full URL from base type and path.
    
    Args:
        base_type: Base URL type ('site', 'sports_core', or 'site_web')
        path: API path
    
    Returns:
        Full URL
    """
    base_urls = {
        "site": "https://site.api.espn.com",
        "sports_core": "https://sports.core.api.espn.com",
        "site_web": "https://site.web.api.espn.com",
    }
    
    if base_type not in base_urls:
        raise ValueError(f"Invalid base type: {base_type}")
    
    base_url = base_urls[base_type]
    path = path.lstrip("/")
    return f"{base_url}/{path}"

