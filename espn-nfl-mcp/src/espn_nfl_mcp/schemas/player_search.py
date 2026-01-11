"""Pydantic schemas for player search responses."""

from pydantic import BaseModel, Field
from typing import Optional, List


class PlayerSearchResult(BaseModel):
    """Player search result schema."""
    
    athlete_id: str = Field(description="ESPN athlete/player ID")
    name: str = Field(description="Player full name")
    first_name: Optional[str] = Field(None, description="First name")
    last_name: Optional[str] = Field(None, description="Last name")
    team_id: Optional[str] = Field(None, description="ESPN team ID")
    team_name: Optional[str] = Field(None, description="Team name")
    position: Optional[str] = Field(None, description="Position abbreviation")
    position_name: Optional[str] = Field(None, description="Full position name")
    jersey: Optional[str] = Field(None, description="Jersey number")
    match_score: int = Field(description="Match score (0-100, higher is better)")


class PlayerSearchResponse(BaseModel):
    """Player search response schema."""
    
    query: str = Field(description="Search query")
    count: int = Field(description="Number of results")
    players: List[PlayerSearchResult] = Field(
        default_factory=list, description="Search results (sorted by relevance)"
    )

