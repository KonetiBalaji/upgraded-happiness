from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class MessageCreate(BaseModel):
    match_id: int
    message_text: str
    message_type: str = "text"  # 'text', 'voice'
    language_code: Optional[str] = None

class MessageResponse(BaseModel):
    id: int
    match_id: int
    sender_id: int
    receiver_id: int
    message_text: Optional[str]
    message_type: str
    translated_text: Optional[str]
    language_code: Optional[str]
    voice_file_url: Optional[str]
    read: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

