"""Pydantic schemas for team statistics responses."""

from pydantic import BaseModel, Field
from typing import Optional, Dict, Any


class TeamStatsResponse(BaseModel):
    """Team statistics response schema."""
    
    team_id: str = Field(description="ESPN team ID")
    team_name: str = Field(description="Team name")
    season: Optional[int] = Field(None, description="Season year")
    season_type: Optional[int] = Field(None, description="Season type (2=regular, 3=playoffs)")
    statistics: Dict[str, Any] = Field(default_factory=dict, description="All statistics")
    categories: Dict[str, Dict[str, Any]] = Field(
        default_factory=dict, description="Statistics organized by category"
    )

