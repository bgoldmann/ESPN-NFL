"""Pydantic schemas for ATS record responses."""

from pydantic import BaseModel, Field
from typing import Optional, List


class ATSGame(BaseModel):
    """ATS game record schema."""
    
    game_id: str = Field(description="ESPN game ID")
    opponent: str = Field(description="Opponent team name")
    spread: Optional[float] = Field(None, description="Point spread")
    result: str = Field(description="Game result (win/loss)")
    score: str = Field(description="Game score")
    spread_result: str = Field(description="Spread result (cover/fail/push)")


class ATSRecord(BaseModel):
    """ATS record schema."""
    
    wins: int = Field(description="Games where team covered the spread")
    losses: int = Field(description="Games where team failed to cover")
    pushes: int = Field(description="Games where team exactly matched the spread")
    summary: str = Field(description="ATS record summary (e.g., '9-7-1')")
    win_percentage: float = Field(description="ATS win percentage")


class ATSRecordResponse(BaseModel):
    """ATS record response schema."""
    
    team_id: str = Field(description="ESPN team ID")
    team_name: str = Field(description="Team name")
    season: int = Field(description="Season year")
    season_type: int = Field(description="Season type (2=regular, 3=playoffs)")
    ats_record: ATSRecord = Field(description="ATS record summary")
    games: List[ATSGame] = Field(
        default_factory=list, description="Individual game ATS results"
    )

