"""
Points Transaction Model

This module defines the PointsTransaction database model for tracking
all points-related transactions (earnings, redemptions, bonuses) in the
rewards system.
"""

from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime, text
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base

class PointsTransaction(Base):
    """
    PointsTransaction model representing a points transaction.
    
    Tracks all points movements: when users earn points (from helping),
    redeem points (for rewards), or receive bonus points.
    """
    __tablename__ = "points_transactions"
    
    # Primary key
    id = Column(Integer, primary_key=True, index=True)
    
    # Foreign keys
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)  # User who owns this transaction
    match_id = Column(Integer, ForeignKey("matches.id"), nullable=True)  # Associated match (if points from helping)
    
    # Transaction details
    points = Column(Integer, nullable=False)  # Points amount (positive for earned, negative for redeemed)
    transaction_type = Column(String(50), nullable=False)  # Type: 'earned', 'redeemed', or 'bonus'
    description = Column(Text)  # Description of the transaction
    
    # Timestamp
    created_at = Column(DateTime(), server_default=text('CURRENT_TIMESTAMP'))  # When transaction occurred
    
    # Relationships - SQLAlchemy relationships for easy access to related objects
    user = relationship("User", backref="points_transactions")  # Link to User
    match = relationship("Match", backref="points_transactions")  # Link to Match (if applicable)
    
    def __repr__(self):
        """String representation of PointsTransaction object for debugging"""
        return f"<PointsTransaction(id={self.id}, user_id={self.user_id}, points={self.points}, type={self.transaction_type})>"

