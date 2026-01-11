"""Pydantic schemas for depth chart responses."""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any


class DepthChartPlayer(BaseModel):
    """Player in depth chart schema."""
    
    player_id: str = Field(description="ESPN player ID")
    player_name: str = Field(description="Player name")
    jersey: Optional[str] = Field(None, description="Jersey number")
    position: Optional[str] = Field(None, description="Position abbreviation")


class PositionGroup(BaseModel):
    """Position group in depth chart schema."""
    
    position: str = Field(description="Position name")
    players: List[DepthChartPlayer] = Field(
        default_factory=list, description="Players in depth order"
    )


class DepthChartResponse(BaseModel):
    """Depth chart response schema."""
    
    team_id: str = Field(description="ESPN team ID")
    team_name: str = Field(description="Team name")
    depth_chart: Dict[str, PositionGroup] = Field(
        default_factory=dict, description="Depth chart organized by position"
    )

