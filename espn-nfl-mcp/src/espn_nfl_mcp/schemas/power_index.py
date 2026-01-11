"""Pydantic schemas for power index responses."""

from pydantic import BaseModel, Field
from typing import Optional


class PowerIndexResponse(BaseModel):
    """Power index response schema."""
    
    event_id: str = Field(description="ESPN event ID")
    team_id: str = Field(description="ESPN team ID")
    team_name: str = Field(description="Team name")
    power_index: Optional[float] = Field(None, description="Overall power index rating")
    offensive_rating: Optional[float] = Field(None, description="Offensive rating")
    defensive_rating: Optional[float] = Field(None, description="Defensive rating")
    special_teams_rating: Optional[float] = Field(None, description="Special teams rating")
    ranking: Optional[int] = Field(None, description="Team ranking")

