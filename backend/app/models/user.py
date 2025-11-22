"""
User Model

This module defines the User database model representing users of the
FlightBuddy platform. Users can be seekers (elderly travelers), helpers,
or both.
"""

from sqlalchemy import Column, Integer, String, Boolean, DateTime, JSON, text
from sqlalchemy.sql import func
from app.core.database import Base

class User(Base):
    """
    User model representing a user in the FlightBuddy platform.
    
    Users can register as seekers (elderly travelers needing help),
    helpers (people willing to assist), or both.
    """
    __tablename__ = "users"
    
    # Primary key
    id = Column(Integer, primary_key=True, index=True)
    
    # Authentication and contact information
    email = Column(String(255), unique=True, index=True, nullable=False)  # Unique email address
    phone = Column(String(20), unique=True, index=True, nullable=False)  # Unique phone number
    password_hash = Column(String(255), nullable=False)  # Bcrypt hashed password (never store plain text)
    
    # User profile
    name = Column(String(255), nullable=False)  # User's full name
    role = Column(String(20), nullable=False)  # User role: 'seeker', 'helper', or 'both'
    languages_spoken = Column(JSON, nullable=True)  # List of language codes user speaks (e.g., ['en', 'es'])
    
    # Rewards and trust system
    points_balance = Column(Integer, default=0)  # Current points balance for rewards
    trust_score = Column(Integer, default=0)  # Trust score based on completed matches and reviews
    
    # Account verification
    verified = Column(Boolean, default=False)  # Whether account has been verified
    
    # Timestamp
    created_at = Column(DateTime(), server_default=text('CURRENT_TIMESTAMP'))  # Account creation time
    
    def __repr__(self):
        """String representation of User object for debugging"""
        return f"<User(id={self.id}, email={self.email}, role={self.role})>"

