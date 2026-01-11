"""Pydantic schemas for head-to-head odds responses."""

from pydantic import BaseModel, Field
from typing import Optional, List


class PlayerProp(BaseModel):
    """Player prop schema."""
    
    name: str = Field(description="Player name")
    line: Optional[float] = Field(None, description="Prop line (e.g., 285.5 passing yards)")
    odds: Optional[int] = Field(None, description="Odds (American format)")


class HeadToHeadProp(BaseModel):
    """Head-to-head prop schema."""
    
    market: str = Field(description="Market type (e.g., 'Passing Yards', 'Rushing Yards')")
    away_player: PlayerProp = Field(description="Away team player prop")
    home_player: PlayerProp = Field(description="Home team player prop")


class HeadToHeadOddsResponse(BaseModel):
    """Head-to-head odds response schema."""
    
    event_id: str = Field(description="ESPN event ID")
    provider_id: str = Field(description="Betting provider ID")
    count: int = Field(description="Number of head-to-head props")
    props: List[HeadToHeadProp] = Field(
        default_factory=list, description="Head-to-head player props"
    )

