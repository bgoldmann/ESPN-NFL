"""Pydantic schemas for boxscore responses."""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any


class PlayerStats(BaseModel):
    """Player statistics schema."""
    
    name: str = Field(description="Player name")
    position: Optional[str] = Field(None, description="Position abbreviation")
    jersey: Optional[str] = Field(None, description="Jersey number")
    stats: Dict[str, Any] = Field(default_factory=dict, description="Player statistics")


class TeamBoxscoreStats(BaseModel):
    """Team statistics in boxscore."""
    
    total_yds: Optional[int] = Field(None, description="Total yards")
    rushing_yds: Optional[int] = Field(None, description="Rushing yards")
    passing_yds: Optional[int] = Field(None, description="Passing yards")
    first_downs: Optional[int] = Field(None, description="First downs")
    turnovers: Optional[int] = Field(None, description="Turnovers")
    penalties: Optional[int] = Field(None, description="Penalties")
    penalty_yds: Optional[int] = Field(None, description="Penalty yards")
    time_of_possession: Optional[str] = Field(None, description="Time of possession")


class TeamBoxscore(BaseModel):
    """Team boxscore schema."""
    
    team_id: Optional[str] = Field(None, description="ESPN team ID")
    name: Optional[str] = Field(None, description="Team name")
    abbreviation: Optional[str] = Field(None, description="Team abbreviation")
    home_away: Optional[str] = Field(None, description="Home or away")
    team_stats: Optional[TeamBoxscoreStats] = Field(default_factory=dict, description="Team statistics")
    players: List[PlayerStats] = Field(default_factory=list, description="Player statistics")


class BoxscoreResponse(BaseModel):
    """Boxscore response schema."""
    
    event_id: str = Field(description="ESPN event ID")
    teams: List[TeamBoxscore] = Field(default_factory=list, description="Team boxscores")

