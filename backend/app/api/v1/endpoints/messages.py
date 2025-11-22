from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.api.v1.endpoints.auth import get_current_user
from app.models.user import User
from app.models.message import Message
from app.models.match import Match
from app.schemas.message import MessageCreate, MessageResponse
from app.services.translation_service import TranslationService

router = APIRouter()

@router.post("", response_model=MessageResponse, status_code=201)
def send_message(message_data: MessageCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # Verify match exists and user is part of it
    match = db.query(Match).filter(Match.id == message_data.match_id).first()
    if not match:
        raise HTTPException(status_code=404, detail="Match not found")
    
    seeker_user_id = match.seeker_pnr.user_id
    helper_user_id = match.helper_pnr.user_id
    
    if current_user.id not in [seeker_user_id, helper_user_id]:
        raise HTTPException(status_code=403, detail="Access denied")
    
    # Determine receiver
    receiver_id = helper_user_id if current_user.id == seeker_user_id else seeker_user_id
    
    # Translate message if needed
    translation_service = TranslationService()
    translated_text = None
    language_code = message_data.language_code
    
    if message_data.message_text:
        # Detect language and translate
        seeker = db.query(User).filter(User.id == seeker_user_id).first()
        helper = db.query(User).filter(User.id == helper_user_id).first()
        
        if current_user.id == seeker_user_id:
            # Seeker sending - translate to helper's language if needed
            target_language = helper.languages_spoken[0] if (helper.languages_spoken and len(helper.languages_spoken) > 0) else "en"
        else:
            # Helper sending - translate to seeker's language
            target_language = seeker.languages_spoken[0] if (seeker.languages_spoken and len(seeker.languages_spoken) > 0) else "en"
        
        if target_language:
            translated_text = translation_service.translate(message_data.message_text, target_language)
    
    # Create message
    new_message = Message(
        match_id=message_data.match_id,
        sender_id=current_user.id,
        receiver_id=receiver_id,
        message_text=message_data.message_text,
        message_type=message_data.message_type,
        translated_text=translated_text,
        language_code=language_code
    )
    db.add(new_message)
    db.commit()
    db.refresh(new_message)
    
    return new_message

@router.get("/match/{match_id}", response_model=List[MessageResponse])
def get_match_messages(match_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # Verify match exists and user is part of it
    match = db.query(Match).filter(Match.id == match_id).first()
    if not match:
        raise HTTPException(status_code=404, detail="Match not found")
    
    seeker_user_id = match.seeker_pnr.user_id
    helper_user_id = match.helper_pnr.user_id
    
    if current_user.id not in [seeker_user_id, helper_user_id]:
        raise HTTPException(status_code=403, detail="Access denied")
    
    messages = db.query(Message).filter(Message.match_id == match_id).order_by(Message.created_at).all()
    return messages

@router.put("/{message_id}/read", response_model=MessageResponse)
def mark_message_read(message_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    message = db.query(Message).filter(Message.id == message_id).first()
    if not message:
        raise HTTPException(status_code=404, detail="Message not found")
    
    if message.receiver_id != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied")
    
    message.read = True
    db.commit()
    db.refresh(message)
    return message

