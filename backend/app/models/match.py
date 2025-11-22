"""
Match Model

This module defines the Match database model representing matches between
seeker PNRs (elderly travelers) and helper PNRs (people willing to assist)
based on flight information.
"""

from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, text
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base

class Match(Base):
    """
    Match model representing a potential or confirmed match between a seeker
    and a helper based on their flight PNR information.
    
    Matches are created when flight details overlap, allowing seekers and
    helpers to connect and assist each other during travel.
    """
    __tablename__ = "matches"
    
    # Primary key
    id = Column(Integer, primary_key=True, index=True)
    
    # Foreign keys - link to PNR records
    seeker_pnr_id = Column(Integer, ForeignKey("pnrs.id"), nullable=False)  # Seeker's flight PNR
    helper_pnr_id = Column(Integer, ForeignKey("pnrs.id"), nullable=False)  # Helper's flight PNR
    
    # Match details
    match_score = Column(Integer, nullable=False)  # Match quality score (higher = better match)
    match_type = Column(String(20), nullable=False)  # Type: 'exact' (same flight), 'partial' (overlapping), 'leg' (same leg)
    status = Column(String(20), default="pending")  # Status: 'pending', 'accepted', 'completed', 'cancelled'
    matched_legs = Column(String(255))  # JSON string containing details of matched flight legs
    
    # Timestamp
    created_at = Column(DateTime(), server_default=text('CURRENT_TIMESTAMP'))  # When match was created
    
    # Relationships - SQLAlchemy relationships for easy access to related objects
    seeker_pnr = relationship("PNR", foreign_keys=[seeker_pnr_id], backref="seeker_matches")  # Link to seeker's PNR
    helper_pnr = relationship("PNR", foreign_keys=[helper_pnr_id], backref="helper_matches")  # Link to helper's PNR
    
    def __repr__(self):
        """String representation of Match object for debugging"""
        return f"<Match(id={self.id}, score={self.match_score}, type={self.match_type}, status={self.status})>"

