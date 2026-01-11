"""Pydantic schemas for odds history responses."""

from pydantic import BaseModel, Field
from typing import Optional, List


class TeamOddsSnapshot(BaseModel):
    """Team odds snapshot schema."""
    
    moneyline: Optional[int] = Field(None, description="Moneyline odds (American format)")
    spread: Optional[float] = Field(None, description="Point spread")
    spread_odds: Optional[int] = Field(None, description="Spread odds (typically -110)")


class OddsSnapshot(BaseModel):
    """Odds snapshot at a specific time."""
    
    timestamp: str = Field(description="Timestamp (ISO format)")
    away_team_odds: TeamOddsSnapshot = Field(description="Away team odds")
    home_team_odds: TeamOddsSnapshot = Field(description="Home team odds")
    over_under: Optional[float] = Field(None, description="Over/under total")
    over_under_odds: Optional[int] = Field(None, description="Over/under odds")


class OddsHistoryResponse(BaseModel):
    """Odds history response schema."""
    
    event_id: str = Field(description="ESPN event ID")
    provider_id: str = Field(description="Betting provider ID")
    count: int = Field(description="Number of history records")
    latest: Optional[OddsSnapshot] = Field(None, description="Latest odds")
    opening: Optional[OddsSnapshot] = Field(None, description="Opening odds")
    history: List[OddsSnapshot] = Field(
        default_factory=list, description="All odds snapshots (sorted by timestamp)"
    )

