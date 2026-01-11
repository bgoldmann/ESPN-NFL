"""Pydantic schemas for draft responses."""

from pydantic import BaseModel, Field
from typing import Optional, List


class DraftPick(BaseModel):
    """Draft pick schema."""
    
    pick_number: int = Field(description="Overall pick number")
    round: int = Field(description="Draft round number")
    team_id: str = Field(description="ESPN team ID that made the pick")
    team_name: str = Field(description="Team name")
    player_id: Optional[str] = Field(None, description="ESPN player ID")
    player_name: str = Field(description="Player name")
    position: Optional[str] = Field(None, description="Player position")
    college: Optional[str] = Field(None, description="College/university")
    traded: bool = Field(default=False, description="Was this pick traded")
    from_team: Optional[str] = Field(None, description="Original team (if traded)")


class DraftResponse(BaseModel):
    """Draft response schema."""
    
    year: int = Field(description="Draft year")
    total_picks: int = Field(description="Total number of picks")
    picks: List[DraftPick] = Field(
        default_factory=list, description="Draft picks (sorted by pick number)"
    )

