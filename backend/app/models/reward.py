"""
Reward Model

This module defines the Reward database model for the rewards system.
Rewards can be redeemed by users using points earned from helping others.
"""

from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, text
from sqlalchemy.sql import func
from app.core.database import Base

class Reward(Base):
    """
    Reward model representing rewards available in the rewards catalog.
    
    Users can redeem rewards using points earned from completing matches
    and helping other travelers.
    """
    __tablename__ = "rewards"
    
    # Primary key
    id = Column(Integer, primary_key=True, index=True)
    
    # Reward information
    name = Column(String(255), nullable=False)  # Name of the reward
    points_required = Column(Integer, nullable=False)  # Points needed to redeem this reward
    reward_type = Column(String(50), nullable=False)  # Type: 'physical', 'gift_card', or 'cash'
    description = Column(Text)  # Detailed description of the reward
    status = Column(String(20), default="active")  # Status: 'active' or 'inactive'
    
    # Timestamp
    created_at = Column(DateTime(), server_default=text('CURRENT_TIMESTAMP'))  # When reward was created
    
    def __repr__(self):
        """String representation of Reward object for debugging"""
        return f"<Reward(id={self.id}, name={self.name}, points={self.points_required})>"

