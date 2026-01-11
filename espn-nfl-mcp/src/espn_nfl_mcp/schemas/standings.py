"""Pydantic schemas for standings responses."""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any


class TeamStats(BaseModel):
    """Team statistics in standings."""
    
    wins: Optional[int] = Field(None, description="Wins")
    losses: Optional[int] = Field(None, description="Losses")
    ties: Optional[int] = Field(None, description="Ties")
    winpercent: Optional[float] = Field(None, description="Win percentage")
    pointsfor: Optional[int] = Field(None, description="Points for")
    pointsagainst: Optional[int] = Field(None, description="Points against")
    differential: Optional[int] = Field(None, description="Point differential")
    streak: Optional[str] = Field(None, description="Current streak")


class StandingsTeam(BaseModel):
    """Team entry in standings."""
    
    team_id: str = Field(description="ESPN team ID")
    name: str = Field(description="Team name")
    abbreviation: str = Field(description="Team abbreviation")
    stats: TeamStats = Field(description="Team statistics")


class Division(BaseModel):
    """Division in standings."""
    
    division_id: str = Field(description="Division ID")
    name: str = Field(description="Division name")
    abbreviation: str = Field(description="Division abbreviation")
    teams: List[StandingsTeam] = Field(default_factory=list, description="Teams in division")


class Conference(BaseModel):
    """Conference in standings."""
    
    conference_id: str = Field(description="Conference ID")
    name: str = Field(description="Conference name")
    abbreviation: str = Field(description="Conference abbreviation")
    divisions: List[Division] = Field(default_factory=list, description="Divisions in conference")


class StandingsResponse(BaseModel):
    """Standings response schema."""
    
    season: Optional[int] = Field(None, description="Season year")
    season_type: Optional[int] = Field(None, description="Season type (2=regular, 3=playoffs)")
    conferences: Dict[str, Conference] = Field(
        default_factory=dict, description="Conferences (AFC, NFC)"
    )

