"""Pydantic schemas for team responses."""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from espn_nfl_mcp.schemas.common import Venue


class TeamResponse(BaseModel):
    """Team response schema."""
    
    team_id: str = Field(description="ESPN team ID")
    name: str = Field(description="Team name")
    abbreviation: str = Field(description="Team abbreviation")
    location: Optional[str] = Field(None, description="Team location")
    color: Optional[str] = Field(None, description="Primary color (hex)")
    alternate_color: Optional[str] = Field(None, description="Alternate color (hex)")
    logo: Optional[str] = Field(None, description="Team logo URL")
    venue: Optional[Venue] = Field(None, description="Stadium/venue")
    links: List[Dict[str, Any]] = Field(default_factory=list, description="Team links")

