"""Pydantic schemas for team odds performance responses."""

from pydantic import BaseModel, Field
from typing import Optional, List


class Provider(BaseModel):
    """Betting provider schema."""
    
    id: str = Field(description="Provider ID")
    name: str = Field(description="Provider name")


class OddsPerformanceGame(BaseModel):
    """Odds performance game schema."""
    
    game_id: str = Field(description="ESPN game ID")
    game_date: str = Field(description="Game date (ISO format)")
    opponent: str = Field(description="Opponent team name")
    spread: Optional[float] = Field(None, description="Point spread")
    result: str = Field(description="Game result (win/loss)")
    score: str = Field(description="Game score")
    spread_result: str = Field(description="Spread result (cover/fail/push)")
    over_under: Optional[float] = Field(None, description="Over/under line")
    over_under_result: str = Field(description="Over/under result (over/under/push)")
    moneyline_odds: Optional[int] = Field(None, description="Moneyline odds")
    moneyline_result: str = Field(description="Moneyline result (win/loss)")


class TeamOddsPerformanceResponse(BaseModel):
    """Team odds performance response schema."""
    
    team_id: str = Field(description="ESPN team ID")
    team_name: str = Field(description="Team name")
    provider: Provider = Field(description="Betting provider")
    count: int = Field(description="Number of games")
    games: List[OddsPerformanceGame] = Field(
        default_factory=list, description="Historical games with odds performance"
    )

