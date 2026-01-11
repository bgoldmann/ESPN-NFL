"""Pydantic schemas for The Odds API responses."""

from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field


class OddsOutcome(BaseModel):
    """Single betting outcome (e.g., team or over/under)."""
    name: str = Field(..., description="Outcome name (team name or Over/Under)")
    price: Optional[float] = Field(None, description="American odds (e.g., -150, +130)")
    point: Optional[float] = Field(None, description="Point spread or total line")


class OddsMarket(BaseModel):
    """Betting market (h2h, spreads, totals)."""
    key: str = Field(..., description="Market key (h2h, spreads, totals)")
    last_update: Optional[str] = Field(None, description="Last update timestamp")
    outcomes: List[OddsOutcome] = Field(default_factory=list, description="Market outcomes")


class OddsBookmaker(BaseModel):
    """Sportsbook/bookmaker."""
    key: str = Field(..., description="Bookmaker key (draftkings, fanduel, etc.)")
    title: str = Field(..., description="Bookmaker name")
    last_update: Optional[str] = Field(None, description="Last update timestamp")
    markets: List[OddsMarket] = Field(default_factory=list, description="Available markets")


class OddsEvent(BaseModel):
    """Event/game with odds."""
    id: str = Field(..., description="Event ID")
    sport_key: str = Field(..., description="Sport key")
    sport_title: str = Field(..., description="Sport name")
    commence_time: str = Field(..., description="Game start time (ISO 8601)")
    home_team: str = Field(..., description="Home team name")
    away_team: str = Field(..., description="Away team name")
    bookmakers: List[OddsBookmaker] = Field(default_factory=list, description="Sportsbooks with odds")


class SportsListResponse(BaseModel):
    """Response for list of sports."""
    sports: List[Dict[str, Any]] = Field(default_factory=list, description="List of available sports")


class OddsResponse(BaseModel):
    """Response for odds data."""
    events: List[OddsEvent] = Field(default_factory=list, description="Events with odds")
    count: int = Field(0, description="Number of events")


class EventOddsResponse(BaseModel):
    """Response for specific event odds."""
    event: Optional[OddsEvent] = Field(None, description="Event with odds")


class HistoricalOddsResponse(BaseModel):
    """Response for historical odds."""
    events: List[OddsEvent] = Field(default_factory=list, description="Historical events with odds")
    count: int = Field(0, description="Number of events")


class SportsbookComparison(BaseModel):
    """Comparison of odds across sportsbooks."""
    event_id: str = Field(..., description="Event ID")
    market: str = Field(..., description="Market type")
    home_team: str = Field(..., description="Home team")
    away_team: str = Field(..., description="Away team")
    home_odds: List[Dict[str, Any]] = Field(default_factory=list, description="Home team odds by sportsbook")
    away_odds: List[Dict[str, Any]] = Field(default_factory=list, description="Away team odds by sportsbook")
    spread_odds: List[Dict[str, Any]] = Field(default_factory=list, description="Spread odds by sportsbook")
    total_odds: List[Dict[str, Any]] = Field(default_factory=list, description="Total odds by sportsbook")


class BestLinesResponse(BaseModel):
    """Response for best lines."""
    event_id: str = Field(..., description="Event ID")
    home_team: str = Field(..., description="Home team")
    away_team: str = Field(..., description="Away team")
    best_home_odds: Optional[Dict[str, Any]] = Field(None, description="Best home team odds")
    best_away_odds: Optional[Dict[str, Any]] = Field(None, description="Best away team odds")
    best_spread: Optional[Dict[str, Any]] = Field(None, description="Best spread line")
    best_total: Optional[Dict[str, Any]] = Field(None, description="Best total line")
