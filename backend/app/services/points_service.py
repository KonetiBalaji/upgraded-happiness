from sqlalchemy.orm import Session
from app.models.user import User
from app.models.points_transaction import PointsTransaction

class PointsService:
    """Service for points management"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def award_points(self, user_id: int, points: int, transaction_type: str, match_id: int = None, description: str = None):
        """Award points to a user"""
        user = self.db.query(User).filter(User.id == user_id).first()
        if not user:
            return
        
        user.points_balance += points
        
        transaction = PointsTransaction(
            user_id=user_id,
            points=points,
            transaction_type=transaction_type,
            description=description or f"Points awarded: {transaction_type}",
            match_id=match_id
        )
        
        self.db.add(transaction)
        self.db.commit()
    
    def deduct_points(self, user_id: int, points: int, transaction_type: str, match_id: int = None, description: str = None):
        """Deduct points from a user"""
        user = self.db.query(User).filter(User.id == user_id).first()
        if not user:
            return
        
        if user.points_balance < points:
            raise ValueError("Insufficient points")
        
        user.points_balance -= points
        
        transaction = PointsTransaction(
            user_id=user_id,
            points=-points,
            transaction_type=transaction_type,
            description=description or f"Points deducted: {transaction_type}",
            match_id=match_id
        )
        
        self.db.add(transaction)
        self.db.commit()

