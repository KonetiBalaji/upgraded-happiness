from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from datetime import date, datetime
from app.core.database import get_db
from app.api.v1.endpoints.auth import get_current_user
from app.models.user import User
from app.models.pnr import PNR
from app.schemas.pnr import PNRCreate, PNRResponse
from app.services.pnr_service import PNRService
from app.services.matching_service import MatchingService

router = APIRouter()

@router.post("", response_model=PNRResponse, status_code=status.HTTP_201_CREATED)
def create_pnr(pnr_data: PNRCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # Rate limiting: Check if user has exceeded daily limit
    today = date.today()
    today_pnrs = db.query(PNR).filter(
        PNR.user_id == current_user.id,
        PNR.created_at >= datetime.combine(today, datetime.min.time())
    ).count()
    
    if today_pnrs >= 5:
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Daily PNR entry limit reached (5 per day)"
        )
    
    # Validate PNR format
    if not PNRService.validate_pnr_format(pnr_data.pnr_number):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid PNR format"
        )
    
    # Check for duplicate PNR
    existing_pnr = db.query(PNR).filter(PNR.pnr_number == pnr_data.pnr_number).first()
    if existing_pnr and existing_pnr.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="PNR already registered by another user"
        )
    
    # Create PNR
    new_pnr = PNR(
        user_id=current_user.id,
        **pnr_data.dict()
    )
    db.add(new_pnr)
    db.commit()
    db.refresh(new_pnr)
    
    # Try to find matches
    matching_service = MatchingService(db)
    matches = matching_service.find_matches(new_pnr.id)
    
    return new_pnr

@router.get("", response_model=List[PNRResponse])
def get_user_pnrs(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    pnrs = db.query(PNR).filter(PNR.user_id == current_user.id).all()
    return pnrs

@router.get("/{pnr_id}", response_model=PNRResponse)
def get_pnr(pnr_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    pnr = db.query(PNR).filter(PNR.id == pnr_id, PNR.user_id == current_user.id).first()
    if not pnr:
        raise HTTPException(status_code=404, detail="PNR not found")
    return pnr

@router.delete("/{pnr_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_pnr(pnr_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    pnr = db.query(PNR).filter(PNR.id == pnr_id, PNR.user_id == current_user.id).first()
    if not pnr:
        raise HTTPException(status_code=404, detail="PNR not found")
    db.delete(pnr)
    db.commit()
    return None

