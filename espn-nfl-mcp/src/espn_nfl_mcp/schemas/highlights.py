"""Pydantic schemas for highlights responses."""

from pydantic import BaseModel, Field
from typing import Optional, List


class Highlight(BaseModel):
    """Highlight schema."""
    
    video_id: str = Field(description="Video ID")
    title: str = Field(description="Video title")
    description: Optional[str] = Field(None, description="Video description")
    thumbnail_url: Optional[str] = Field(None, description="Thumbnail image URL")
    video_url: Optional[str] = Field(None, description="Video URL")
    duration: Optional[str] = Field(None, description="Video duration")
    published: Optional[str] = Field(None, description="Published date")


class HighlightsResponse(BaseModel):
    """Highlights response schema."""
    
    event_id: str = Field(description="ESPN event ID")
    count: int = Field(description="Number of highlights")
    highlights: List[Highlight] = Field(default_factory=list, description="List of highlights")

