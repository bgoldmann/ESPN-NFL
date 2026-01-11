"""Pydantic schemas for matchup history responses."""

from pydantic import BaseModel, Field
from typing import Optional, List


class MatchupGame(BaseModel):
    """Historical matchup game schema."""
    
    event_id: str = Field(description="ESPN event ID")
    date: str = Field(description="Game date (ISO format)")
    home_team: Optional[str] = Field(None, description="Home team name")
    away_team: Optional[str] = Field(None, description="Away team name")
    home_score: Optional[int] = Field(None, description="Home team score")
    away_score: Optional[int] = Field(None, description="Away team score")
    winner: Optional[str] = Field(None, description="Winning team name")
    status: str = Field(description="Game status")


class HeadToHeadRecord(BaseModel):
    """Head-to-head record schema."""
    
    team_1_wins: int = Field(description="Team 1 wins")
    team_2_wins: int = Field(description="Team 2 wins")
    ties: int = Field(description="Ties")


class MatchupHistoryResponse(BaseModel):
    """Matchup history response schema."""
    
    team_id_1: str = Field(description="First team ID")
    team_name_1: str = Field(description="First team name")
    team_id_2: str = Field(description="Second team ID")
    team_name_2: str = Field(description="Second team name")
    head_to_head: HeadToHeadRecord = Field(description="Head-to-head record")
    total_games: int = Field(description="Total number of games found")
    matchups: List[MatchupGame] = Field(
        default_factory=list, description="Recent matchups (sorted by date, most recent first)"
    )

