"""Pydantic schemas for news responses."""

from pydantic import BaseModel, Field
from typing import Optional, List


class NewsArticle(BaseModel):
    """News article schema."""
    
    article_id: str = Field(description="Article ID")
    headline: str = Field(description="Article headline")
    description: Optional[str] = Field(None, description="Article description/summary")
    author: Optional[str] = Field(None, description="Author name")
    published: str = Field(description="Published date (ISO format)")
    image_url: Optional[str] = Field(None, description="Article image URL")
    link: Optional[str] = Field(None, description="Article URL")
    tags: List[str] = Field(default_factory=list, description="Article tags/categories")
    team_ids: List[str] = Field(default_factory=list, description="Related team IDs")
    team_names: List[str] = Field(default_factory=list, description="Related team names")


class NewsResponse(BaseModel):
    """News response schema."""
    
    count: int = Field(description="Number of articles")
    articles: List[NewsArticle] = Field(default_factory=list, description="News articles")

