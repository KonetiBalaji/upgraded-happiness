from pydantic import BaseModel, EmailStr, model_validator
from typing import List, Optional
from datetime import datetime

class UserCreate(BaseModel):
    email: EmailStr
    phone: str
    password: str
    name: str
    role: str  # 'seeker', 'helper', 'both'
    languages_spoken: List[str] = []

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    email: str
    phone: str
    name: str
    role: str
    languages_spoken: Optional[List[str]] = None
    points_balance: int
    trust_score: int
    verified: bool
    created_at: datetime
    
    @model_validator(mode='before')
    @classmethod
    def set_default_languages(cls, data: dict) -> dict:
        if isinstance(data, dict) and data.get('languages_spoken') is None:
            data['languages_spoken'] = []
        return data
    
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"

class TokenData(BaseModel):
    email: Optional[str] = None

