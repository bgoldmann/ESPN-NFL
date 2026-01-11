"""Pydantic schemas for venue responses."""

from pydantic import BaseModel, Field
from typing import Optional


class VenueResponse(BaseModel):
    """Venue response schema."""
    
    venue_id: str = Field(default="", description="ESPN venue ID")
    full_name: Optional[str] = Field(None, description="Venue/stadium full name")
    city: Optional[str] = Field(None, description="City")
    state: Optional[str] = Field(None, description="State")
    zip_code: Optional[str] = Field(None, description="ZIP code")
    country: Optional[str] = Field(None, description="Country")
    capacity: Optional[int] = Field(None, description="Stadium capacity")
    surface_type: Optional[str] = Field(None, description="Surface type (grass, turf, etc.)")
    roof_type: Optional[str] = Field(default="open", description="Roof type (open, closed, retractable, dome)")
    indoor: Optional[bool] = Field(None, description="Is indoor stadium")
    dome: Optional[bool] = Field(None, description="Is dome stadium")
    latitude: Optional[float] = Field(None, description="Latitude")
    longitude: Optional[float] = Field(None, description="Longitude")

