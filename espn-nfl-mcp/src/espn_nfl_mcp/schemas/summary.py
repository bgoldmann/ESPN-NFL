"""Pydantic schemas for game summary responses."""

from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List
from espn_nfl_mcp.schemas.common import Weather, Venue


class TopPerformer(BaseModel):
    """Top performer schema."""
    
    name: str = Field(description="Player name")
    position: Optional[str] = Field(None, description="Player position")
    stats: Dict[str, Any] = Field(default_factory=dict, description="Player statistics")


class TeamStatistics(BaseModel):
    """Team statistics schema."""
    
    total_yds: Optional[int] = Field(None, description="Total yards")
    rushing_yds: Optional[int] = Field(None, description="Rushing yards")
    passing_yds: Optional[int] = Field(None, description="Passing yards")
    points: Optional[int] = Field(None, description="Points scored")
    turnovers: Optional[int] = Field(None, description="Turnovers")
    penalties: Optional[int] = Field(None, description="Penalties")
    time_of_possession: Optional[str] = Field(None, description="Time of possession")


class GameInfo(BaseModel):
    """Game information schema."""
    
    attendance: Optional[int] = Field(None, description="Attendance")
    venue: Optional[Venue] = Field(None, description="Stadium/venue")
    date: str = Field(description="Game date")


class GameSummaryResponse(BaseModel):
    """Game summary response schema."""
    
    event_id: str = Field(description="ESPN event ID")
    final_score: Optional[str] = Field(None, description="Final score (e.g., '21-17')")
    top_performers: Dict[str, List[TopPerformer]] = Field(
        default_factory=dict, description="Top performers by team (home/away)"
    )
    team_stats: Dict[str, TeamStatistics] = Field(
        default_factory=dict, description="Team statistics (home/away)"
    )
    weather: Optional[Weather] = Field(None, description="Weather conditions")
    game_info: Optional[GameInfo] = Field(None, description="Game information")

