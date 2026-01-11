"""Pydantic schemas for injuries responses."""

from pydantic import BaseModel, Field
from typing import Optional, List


class Injury(BaseModel):
    """Injury schema."""
    
    player_id: str = Field(description="ESPN player ID")
    player_name: str = Field(description="Player name")
    position: Optional[str] = Field(None, description="Player position")
    team_id: str = Field(description="ESPN team ID")
    team_name: str = Field(description="Team name")
    status: str = Field(description="Injury status")
    injury_type: Optional[str] = Field(None, description="Injury type")
    injury_date: Optional[str] = Field(None, description="Injury date")


class InjuriesResponse(BaseModel):
    """Injuries response schema."""
    
    count: int = Field(description="Number of injuries")
    injuries: List[Injury] = Field(default_factory=list, description="List of injuries")

