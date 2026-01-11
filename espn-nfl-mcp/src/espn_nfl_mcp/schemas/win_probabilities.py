"""Pydantic schemas for win probabilities responses."""

from pydantic import BaseModel, Field
from typing import Optional, List


class WinProbabilitySnapshot(BaseModel):
    """Win probability snapshot at a specific time."""
    
    timestamp: str = Field(description="Timestamp (ISO format)")
    away_team_id: str = Field(description="Away team ID")
    away_win_probability: float = Field(description="Away team win probability (0.0-1.0)")
    away_score: int = Field(description="Away team score at this moment")
    home_team_id: str = Field(description="Home team ID")
    home_win_probability: float = Field(description="Home team win probability (0.0-1.0)")
    home_score: int = Field(description="Home team score at this moment")
    play_id: Optional[str] = Field(None, description="Associated play ID (if during game)")


class LatestProbabilities(BaseModel):
    """Latest win probabilities."""
    
    timestamp: str = Field(description="Timestamp (ISO format)")
    away_team_id: str = Field(description="Away team ID")
    away_win_probability: float = Field(description="Away team win probability (0.0-1.0)")
    away_score: int = Field(description="Away team score")
    home_team_id: str = Field(description="Home team ID")
    home_win_probability: float = Field(description="Home team win probability (0.0-1.0)")
    home_score: int = Field(description="Home team score")
    play_id: Optional[str] = Field(None, description="Associated play ID")


class WinProbabilitiesResponse(BaseModel):
    """Win probabilities response schema."""
    
    event_id: str = Field(description="ESPN event ID")
    count: int = Field(description="Number of probability snapshots")
    latest: Optional[LatestProbabilities] = Field(None, description="Latest probabilities")
    probabilities: List[WinProbabilitySnapshot] = Field(
        default_factory=list, description="All probability snapshots (sorted by timestamp)"
    )

