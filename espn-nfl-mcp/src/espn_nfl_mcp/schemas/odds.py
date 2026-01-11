"""Pydantic schemas for odds responses."""

from pydantic import BaseModel, Field
from typing import Optional, Dict, Any


class Provider(BaseModel):
    """Betting provider schema."""
    
    id: str = Field(description="Provider ID")
    name: str = Field(description="Provider name")


class TeamOddsSnapshot(BaseModel):
    """Team odds snapshot (open/current/closing)."""
    
    moneyline: Optional[int] = Field(None, description="Moneyline odds (American format)")
    spread: Optional[float] = Field(None, description="Point spread")
    spread_odds: Optional[int] = Field(None, description="Spread odds (American format)")
    over_under_odds: Optional[int] = Field(None, description="Over/under odds (American format)")
    
    class Config:
        """Pydantic config."""
        extra = "allow"  # Allow extra fields


class TeamOdds(BaseModel):
    """Team odds schema."""
    
    team_id: Optional[str] = Field(None, description="ESPN team ID")
    is_favorite: bool = Field(default=False, description="Is favorite")
    is_underdog: bool = Field(default=False, description="Is underdog")
    current: Optional[TeamOddsSnapshot] = Field(default_factory=lambda: TeamOddsSnapshot(), description="Current odds")
    opening: Optional[TeamOddsSnapshot] = Field(default_factory=lambda: TeamOddsSnapshot(), description="Opening odds")
    closing: Optional[TeamOddsSnapshot] = Field(None, description="Closing odds (if available)")
    implied_probability: Optional[float] = Field(
        None, description="Implied probability from moneyline (0-1)"
    )
    
    class Config:
        """Pydantic config."""
        extra = "allow"  # Allow extra fields


class OddsResponse(BaseModel):
    """Odds response schema."""
    
    event_id: str = Field(description="ESPN event ID")
    provider: Optional[Provider] = Field(default_factory=lambda: Provider(id="", name=""), description="Betting provider")
    details: Optional[str] = Field(None, description="Location details (e.g., 'LAS VEGAS')")
    spread: Optional[float] = Field(None, description="Point spread (positive = away favored)")
    over_under: Optional[float] = Field(None, description="Over/under total points")
    away_team: Optional[TeamOdds] = Field(default_factory=lambda: TeamOdds(team_id="", current=TeamOddsSnapshot(), opening=TeamOddsSnapshot()), description="Away team odds")
    home_team: Optional[TeamOdds] = Field(default_factory=lambda: TeamOdds(team_id="", current=TeamOddsSnapshot(), opening=TeamOddsSnapshot()), description="Home team odds")
    
    class Config:
        """Pydantic config."""
        extra = "allow"  # Allow extra fields

