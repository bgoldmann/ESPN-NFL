"""Pydantic schemas for schedule responses."""

from pydantic import BaseModel, Field
from typing import Optional, List


class ScheduleGame(BaseModel):
    """Game in schedule schema."""
    
    event_id: str = Field(description="ESPN event ID")
    date: str = Field(description="Game date (ISO format)")
    week: Optional[int] = Field(None, description="Week number")
    opponent: Optional[str] = Field(None, description="Opponent team name")
    opponent_id: Optional[str] = Field(None, description="Opponent team ID")
    home_away: Optional[str] = Field(None, description="Home or away ('home'/'away')")
    home_team: Optional[str] = Field(None, description="Home team name")
    away_team: Optional[str] = Field(None, description="Away team name")
    status: str = Field(description="Game status")
    result: Optional[str] = Field(None, description="Result (W/L/T) if game is complete")
    score: Optional[str] = Field(None, description="Game score (e.g., '17-21')")


class ScheduleResponse(BaseModel):
    """Schedule response schema."""
    
    team_id: Optional[str] = Field(None, description="ESPN team ID (if team-specific)")
    team_name: Optional[str] = Field(None, description="Team name (if team-specific)")
    season: Optional[int] = Field(None, description="Season year")
    season_type: Optional[int] = Field(None, description="Season type (2=regular, 3=playoffs)")
    schedule: List[ScheduleGame] = Field(default_factory=list, description="Schedule games")

