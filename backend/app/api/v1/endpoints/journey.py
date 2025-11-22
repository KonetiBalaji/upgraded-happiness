from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.api.v1.endpoints.auth import get_current_user
from app.models.user import User
from app.services.journey_service import JourneyService

router = APIRouter()

@router.get("/instructions/{pnr_id}")
def get_journey_instructions(
    pnr_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get automatic journey instructions for a PNR"""
    journey_service = JourneyService(db)
    instructions = journey_service.get_journey_instructions(pnr_id)
    return {"instructions": instructions}

@router.get("/leg-matches")
def get_leg_to_leg_matches(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all leg-to-leg matches for current user's journey"""
    journey_service = JourneyService(db)
    matches = journey_service.get_leg_to_leg_matches(current_user.id)
    return {"leg_matches": matches}

