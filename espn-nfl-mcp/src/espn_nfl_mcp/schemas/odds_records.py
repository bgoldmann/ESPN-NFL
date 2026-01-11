"""Pydantic schemas for odds records responses."""

from pydantic import BaseModel, Field


class OddsContextRecord(BaseModel):
    """Odds context record schema (favorite or underdog)."""
    
    wins: int = Field(description="Wins")
    losses: int = Field(description="Losses")
    summary: str = Field(description="Record summary (e.g., '11-2')")
    win_percentage: float = Field(description="Win percentage")


class OverUnderRecord(BaseModel):
    """Over/under record schema."""
    
    over: int = Field(description="Over results")
    under: int = Field(description="Under results")
    pushes: int = Field(description="Push results")
    summary: str = Field(description="Record summary (e.g., '8-8-1')")


class OddsRecordsResponse(BaseModel):
    """Odds records response schema."""
    
    team_id: str = Field(description="ESPN team ID")
    team_name: str = Field(description="Team name")
    season: int = Field(description="Season year")
    as_favorite: OddsContextRecord = Field(description="Record as favorite")
    as_underdog: OddsContextRecord = Field(description="Record as underdog")
    over_under: OverUnderRecord = Field(description="Over/under record")

