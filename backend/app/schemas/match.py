from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from app.schemas.pnr import PNRResponse

class MatchResponse(BaseModel):
    id: int
    seeker_pnr: PNRResponse
    helper_pnr: PNRResponse
    match_score: int
    match_type: str
    status: str
    matched_legs: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True

class MatchAccept(BaseModel):
    match_id: int
    accept: bool  # True to accept, False to reject

