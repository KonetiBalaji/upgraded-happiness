from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.api.v1.endpoints.auth import get_current_user
from app.models.user import User
from app.models.reward import Reward
from app.models.points_transaction import PointsTransaction
from app.schemas.points import RewardResponse, PointsTransactionResponse
from app.services.points_service import PointsService

router = APIRouter()

@router.get("/catalog", response_model=List[RewardResponse])
def get_rewards_catalog(db: Session = Depends(get_db)):
    rewards = db.query(Reward).filter(Reward.status == "active").all()
    return rewards

@router.post("/redeem/{reward_id}")
def redeem_reward(reward_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    reward = db.query(Reward).filter(Reward.id == reward_id, Reward.status == "active").first()
    if not reward:
        raise HTTPException(status_code=404, detail="Reward not found")
    
    if current_user.points_balance < reward.points_required:
        raise HTTPException(status_code=400, detail="Insufficient points")
    
    # Redeem reward
    points_service = PointsService(db)
    points_service.deduct_points(current_user.id, reward.points_required, f"redeemed_{reward.name}", None)
    
    return {"message": f"Reward '{reward.name}' redeemed successfully", "remaining_points": current_user.points_balance - reward.points_required}

@router.get("/transactions", response_model=List[PointsTransactionResponse])
def get_points_transactions(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    transactions = db.query(PointsTransaction).filter(
        PointsTransaction.user_id == current_user.id
    ).order_by(PointsTransaction.created_at.desc()).all()
    return transactions

