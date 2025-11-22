from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import or_
from typing import List
from app.core.database import get_db
from app.api.v1.endpoints.auth import get_current_user
from app.models.user import User
from app.models.match import Match
from app.models.pnr import PNR
from app.schemas.match import MatchResponse, MatchAccept
from app.services.matching_service import MatchingService
from app.services.points_service import PointsService

router = APIRouter()

@router.get("", response_model=List[MatchResponse])
def get_matches(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # Get user's PNR IDs
    user_pnr_ids = [pnr.id for pnr in db.query(PNR).filter(PNR.user_id == current_user.id).all()]
    
    # Get matches where user is either seeker or helper
    matches = db.query(Match).filter(
        or_(
            Match.seeker_pnr_id.in_(user_pnr_ids),
            Match.helper_pnr_id.in_(user_pnr_ids)
        )
    ).all()
    return matches

@router.get("/{match_id}", response_model=MatchResponse)
def get_match(match_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    match = db.query(Match).filter(Match.id == match_id).first()
    if not match:
        raise HTTPException(status_code=404, detail="Match not found")
    
    # Verify user has access to this match
    seeker_user_id = match.seeker_pnr.user_id
    helper_user_id = match.helper_pnr.user_id
    
    if current_user.id not in [seeker_user_id, helper_user_id]:
        raise HTTPException(status_code=403, detail="Access denied")
    
    return match

@router.post("/{match_id}/accept", response_model=MatchResponse)
def accept_match(match_id: int, accept_data: MatchAccept, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    match = db.query(Match).filter(Match.id == match_id).first()
    if not match:
        raise HTTPException(status_code=404, detail="Match not found")
    
    # Verify user has access
    seeker_user_id = match.seeker_pnr.user_id
    helper_user_id = match.helper_pnr.user_id
    
    if current_user.id not in [seeker_user_id, helper_user_id]:
        raise HTTPException(status_code=403, detail="Access denied")
    
    if accept_data.accept:
        match.status = "accepted"
        # Award points for successful match
        points_service = PointsService(db)
        points_service.award_points(seeker_user_id, 50, "match_found", match.id)
        points_service.award_points(helper_user_id, 50, "match_found", match.id)
    else:
        match.status = "cancelled"
    
    db.commit()
    db.refresh(match)
    return match

@router.post("/{match_id}/complete", response_model=MatchResponse)
def complete_match(match_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    match = db.query(Match).filter(Match.id == match_id).first()
    if not match:
        raise HTTPException(status_code=404, detail="Match not found")
    
    if match.status != "accepted":
        raise HTTPException(status_code=400, detail="Match must be accepted before completion")
    
    match.status = "completed"
    
    # Award completion points
    points_service = PointsService(db)
    points_service.award_points(match.helper_pnr.user_id, 100, "assistance_completed", match.id)
    
    db.commit()
    db.refresh(match)
    return match

