"""Pydantic schemas for weather responses."""

from pydantic import BaseModel, Field
from typing import Optional, List
from espn_nfl_mcp.schemas.common import Weather


class VenueInfo(BaseModel):
    """Venue information for weather context."""
    
    id: Optional[str] = Field(None, description="Venue ID")
    full_name: Optional[str] = Field(None, description="Venue full name")
    city: Optional[str] = Field(None, description="City")
    state: Optional[str] = Field(None, description="State")
    indoor: Optional[bool] = Field(None, description="Indoor stadium")
    dome: Optional[bool] = Field(None, description="Dome stadium")


class TeamReference(BaseModel):
    """Team reference for weather context."""
    
    team_id: str = Field(description="ESPN team ID")
    name: str = Field(description="Team name")


class WeatherResponse(BaseModel):
    """Weather response schema."""
    
    event_id: str = Field(description="ESPN event ID")
    date: str = Field(description="Game date (ISO format)")
    venue: Optional[VenueInfo] = Field(None, description="Venue information")
    weather: Optional[Weather] = Field(None, description="Weather conditions")
    teams: List[TeamReference] = Field(default_factory=list, description="Teams playing")

