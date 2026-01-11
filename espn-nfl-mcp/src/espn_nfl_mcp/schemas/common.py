"""Common Pydantic schemas shared across all tools."""

from pydantic import BaseModel, Field
from typing import Optional


class Team(BaseModel):
    """NFL team schema."""
    
    id: str
    name: str
    abbreviation: str
    display_name: str
    logo: Optional[str] = None
    color: Optional[str] = None
    alternate_color: Optional[str] = None


class GameStatus(BaseModel):
    """Game status schema."""
    
    type: str = Field(description="Status type (STATUS_FINAL, STATUS_IN_PROGRESS, STATUS_SCHEDULED)")
    detail: str
    clock: Optional[int] = Field(None, description="Clock in seconds")
    period: Optional[int] = Field(None, description="Period/quarter number")


class Weather(BaseModel):
    """Weather conditions schema."""
    
    display_name: Optional[str] = None
    temperature: Optional[int] = Field(None, description="Temperature in Fahrenheit")
    high_temperature: Optional[int] = Field(None, description="High temperature in Fahrenheit")
    wind_speed: Optional[int] = Field(None, description="Wind speed in mph")
    wind_direction: Optional[str] = Field(None, description="Wind direction (e.g., 'NE')")
    condition_id: Optional[str] = None


class Venue(BaseModel):
    """Stadium/venue schema."""
    
    id: str
    full_name: str
    city: Optional[str] = None
    state: Optional[str] = None
    capacity: Optional[int] = None
    surface: Optional[str] = Field(None, description="Surface type (grass, turf)")
    roof_type: Optional[str] = Field(None, description="Roof type (open, closed, retractable, dome)")


class Player(BaseModel):
    """Base player schema."""
    
    id: str
    name: str
    position: Optional[str] = None
    jersey: Optional[str] = None
    team_id: Optional[str] = None

