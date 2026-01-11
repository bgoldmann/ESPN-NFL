"""Pydantic schemas for roster responses."""

from pydantic import BaseModel, Field
from typing import Optional, List


class RosterPlayer(BaseModel):
    """Player in roster schema."""
    
    athlete_id: str = Field(description="ESPN athlete/player ID")
    name: str = Field(description="Player full name")
    first_name: Optional[str] = Field(None, description="First name")
    last_name: Optional[str] = Field(None, description="Last name")
    position: Optional[str] = Field(None, description="Position abbreviation (QB, RB, etc.)")
    position_name: Optional[str] = Field(None, description="Full position name")
    jersey: Optional[str] = Field(None, description="Jersey number")
    height: Optional[str] = Field(None, description="Height (e.g., '6'3\"')")
    weight: Optional[int] = Field(None, description="Weight in pounds")
    age: Optional[int] = Field(None, description="Age")
    experience: Optional[int] = Field(None, description="Years of experience")
    status: str = Field(default="Active", description="Player status (Active, Injured, etc.)")
    birth_city: Optional[str] = Field(None, description="Birth city")
    birth_state: Optional[str] = Field(None, description="Birth state")
    birth_country: Optional[str] = Field(None, description="Birth country")


class RosterResponse(BaseModel):
    """Roster response schema."""
    
    team_id: str = Field(description="ESPN team ID")
    team_name: str = Field(description="Team name")
    roster: List[RosterPlayer] = Field(default_factory=list, description="Team roster")

