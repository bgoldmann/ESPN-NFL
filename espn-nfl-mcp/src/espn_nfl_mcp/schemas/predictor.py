"""Pydantic schemas for predictor responses."""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any


class TeamPrediction(BaseModel):
    """Team prediction schema."""
    
    team_id: str = Field(description="ESPN team ID")
    team_name: str = Field(description="Team name")
    win_probability: Optional[float] = Field(None, description="Win probability (0.0-1.0)")
    average_score: Optional[float] = Field(None, description="Average projected score")
    spread: Optional[float] = Field(None, description="Projected spread")


class GameProjection(BaseModel):
    """Game projection schema."""
    
    away_team_score: Optional[int] = Field(None, description="Projected away team score")
    home_team_score: Optional[int] = Field(None, description="Projected home team score")
    total_points: Optional[int] = Field(None, description="Projected total points")


class KeyFactor(BaseModel):
    """Key factor schema."""
    
    factor: str = Field(description="Factor name (e.g., 'Home Field Advantage')")
    impact: str = Field(description="Impact description (e.g., '+2.5 points')")


class PredictorResponse(BaseModel):
    """Predictor response schema."""
    
    event_id: str = Field(description="ESPN event ID")
    season: Optional[int] = Field(None, description="Season year")
    week: Optional[int] = Field(None, description="Week number")
    game_date: str = Field(description="Game date (ISO format)")
    away_team: TeamPrediction = Field(description="Away team predictions")
    home_team: TeamPrediction = Field(description="Home team predictions")
    game_projection: GameProjection = Field(description="Game score projection")
    key_factors: List[KeyFactor] = Field(
        default_factory=list, description="Key factors affecting the game"
    )

