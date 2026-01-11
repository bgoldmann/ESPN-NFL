"""Pydantic schemas for play-by-play responses."""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any


class Play(BaseModel):
    """Play schema."""
    
    play_id: str = Field(description="Play ID")
    drive_id: str = Field(description="Drive ID")
    period: Optional[int] = Field(None, description="Period/quarter number")
    clock: Optional[str] = Field(None, description="Game clock")
    type: Optional[str] = Field(None, description="Play type")
    text: str = Field(description="Play description text")
    scoring_play: bool = Field(default=False, description="Is scoring play")
    start_yard_line: Optional[int] = Field(None, description="Start yard line")
    end_yard_line: Optional[int] = Field(None, description="End yard line")
    result: Optional[Dict[str, Any]] = Field(None, description="Play result")


class PlayByPlayResponse(BaseModel):
    """Play-by-play response schema."""
    
    event_id: str = Field(description="ESPN event ID")
    total_plays: int = Field(description="Total number of plays")
    drives: int = Field(description="Total number of drives")
    plays: List[Play] = Field(default_factory=list, description="List of plays")

