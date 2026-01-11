"""Pydantic schemas for game summary composite responses."""

from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List
from espn_nfl_mcp.schemas.common import Weather


# Import types from summary schema - handle gracefully if not available
try:
    from espn_nfl_mcp.schemas.summary import TopPerformer, TeamStatistics
except ImportError:
    # Fallback if summary types not available
    TopPerformer = Dict[str, Any]
    TeamStatistics = Dict[str, Any]

try:
    from espn_nfl_mcp.schemas.odds import EventOddsResponse as OddsResponse
except ImportError:
    OddsResponse = Dict[str, Any]


class TeamScore(BaseModel):
    """Team with score schema."""
    
    team_id: str = Field(description="ESPN team ID")
    name: str = Field(description="Team name")
    abbreviation: str = Field(description="Team abbreviation")
    score: Optional[int] = Field(None, description="Team score")


class GameStatus(BaseModel):
    """Game status schema."""
    
    type: str = Field(description="Status type")
    detail: str = Field(description="Status detail")
    clock: Optional[str] = Field(None, description="Game clock")
    period: Optional[int] = Field(None, description="Period/quarter")


class VenueInfo(BaseModel):
    """Venue information schema."""
    
    id: Optional[str] = Field(None, description="Venue ID")
    full_name: Optional[str] = Field(None, description="Venue full name")
    city: Optional[str] = Field(None, description="City")
    state: Optional[str] = Field(None, description="State")


class GameSummaryResponse(BaseModel):
    """Comprehensive game summary response schema."""
    
    event_id: str = Field(description="ESPN event ID")
    date: str = Field(description="Game date (ISO format)")
    name: str = Field(description="Game name")
    short_name: Optional[str] = Field(None, description="Short game name")
    home_team: TeamScore = Field(description="Home team")
    away_team: TeamScore = Field(description="Away team")
    final_score: Optional[str] = Field(None, description="Final score (e.g., '17-21')")
    status: GameStatus = Field(description="Game status")
    venue: Optional[VenueInfo] = Field(None, description="Venue information")
    attendance: Optional[int] = Field(None, description="Attendance")
    top_performers: Dict[str, Any] = Field(
        default_factory=dict, description="Top performers by team (home/away)"
    )
    team_stats: Dict[str, Any] = Field(
        default_factory=dict, description="Team statistics (home/away)"
    )
    weather: Optional[Weather] = Field(None, description="Weather conditions")
    odds: Optional[OddsResponse] = Field(None, description="Betting odds")

