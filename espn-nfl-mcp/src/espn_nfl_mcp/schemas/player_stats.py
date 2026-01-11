"""Pydantic schemas for player statistics responses."""

from pydantic import BaseModel, Field
from typing import Optional, Dict, Any


class PlayerStatsResponse(BaseModel):
    """Player statistics response schema."""
    
    athlete_id: str = Field(description="ESPN athlete/player ID")
    player_name: str = Field(description="Player name")
    position: Optional[str] = Field(None, description="Player position")
    team_id: Optional[str] = Field(None, description="ESPN team ID")
    team_name: Optional[str] = Field(None, description="Team name")
    season: Optional[int] = Field(None, description="Season year")
    statistics: Dict[str, Any] = Field(default_factory=dict, description="All statistics")
    categories: Dict[str, Dict[str, Any]] = Field(
        default_factory=dict, description="Statistics organized by category"
    )

