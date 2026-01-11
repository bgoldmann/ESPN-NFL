"""Pydantic schemas for transactions responses."""

from pydantic import BaseModel, Field
from typing import Optional, List


class Transaction(BaseModel):
    """Transaction schema."""
    
    transaction_id: str = Field(description="Transaction ID")
    type: str = Field(description="Transaction type (Trade, Signing, Release, etc.)")
    date: str = Field(description="Transaction date")
    description: Optional[str] = Field(None, description="Transaction description")
    player_id: Optional[str] = Field(None, description="ESPN player ID")
    player_name: str = Field(description="Player name")
    position: Optional[str] = Field(None, description="Player position")
    from_team_id: Optional[str] = Field(None, description="From team ID")
    from_team_name: Optional[str] = Field(None, description="From team name")
    to_team_id: Optional[str] = Field(None, description="To team ID")
    to_team_name: Optional[str] = Field(None, description="To team name")


class TransactionsResponse(BaseModel):
    """Transactions response schema."""
    
    count: int = Field(description="Number of transactions")
    transactions: List[Transaction] = Field(
        default_factory=list, description="List of transactions"
    )

