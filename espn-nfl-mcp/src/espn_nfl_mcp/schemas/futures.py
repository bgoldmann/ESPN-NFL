"""Pydantic schemas for futures betting responses."""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any


class Provider(BaseModel):
    """Betting provider schema."""
    
    id: str = Field(description="Provider ID")
    name: str = Field(description="Provider name")


class Selection(BaseModel):
    """Futures selection schema."""
    
    type: str = Field(description="Selection type (team or player)")
    id: str = Field(description="Team or player ID")
    name: str = Field(description="Team or player name")
    odds: Optional[int] = Field(None, description="Odds (American format)")
    rank: int = Field(description="Rank (1 = favorite)")


class Future(BaseModel):
    """Future market schema."""
    
    market: str = Field(description="Market name (e.g., 'Super Bowl Winner', 'MVP')")
    provider: Provider = Field(description="Betting provider")
    selections: List[Selection] = Field(
        default_factory=list, description="Market selections (sorted by rank)"
    )


class FuturesResponse(BaseModel):
    """Futures response schema."""
    
    season: int = Field(description="Season year")
    count: int = Field(description="Total number of futures markets")
    markets: Dict[str, List[Future]] = Field(
        default_factory=dict, description="Futures grouped by market name"
    )
    futures: List[Future] = Field(
        default_factory=list, description="All futures markets"
    )

