"""Pydantic schemas for scoreboard responses."""

from pydantic import BaseModel, Field
from typing import Optional, List
from espn_nfl_mcp.schemas.common import Team, GameStatus, Weather, Venue


class TeamScore(BaseModel):
    """Team with score."""
    
    id: str
    name: str
    abbreviation: str
    score: int = Field(description="Team score")


class Game(BaseModel):
    """NFL game schema."""
    
    event_id: str = Field(description="ESPN event ID")
    name: str = Field(description="Game name")
    short_name: Optional[str] = Field(None, description="Short game name")
    date: str = Field(description="Game date (ISO format)")
    home_team: TeamScore
    away_team: TeamScore
    status: GameStatus
    week: Optional[int] = Field(None, description="Week number")
    season: Optional[int] = Field(None, description="Season year")
    season_type: Optional[int] = Field(None, description="Season type (2=regular, 3=playoffs)")
    weather: Optional[Weather] = Field(None, description="Weather conditions")
    venue: Optional[Venue] = Field(None, description="Stadium/venue information")


class ScoreboardResponse(BaseModel):
    """Scoreboard response schema."""
    
    date: str = Field(description="Scoreboard date (YYYYMMDD format)")
    games: List[Game] = Field(default_factory=list, description="List of games")

