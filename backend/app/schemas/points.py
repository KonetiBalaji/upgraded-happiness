from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class PointsTransactionResponse(BaseModel):
    id: int
    user_id: int
    points: int
    transaction_type: str
    description: Optional[str]
    created_at: datetime
    
    class Config:
        from_attributes = True

class RewardResponse(BaseModel):
    id: int
    name: str
    points_required: int
    reward_type: str
    description: Optional[str]
    status: str
    
    class Config:
        from_attributes = True

