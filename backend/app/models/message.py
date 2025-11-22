"""
Message Model

This module defines the Message database model for storing messages
between matched users (seekers and helpers) in the FlightBuddy platform.
Supports text messages, voice messages, and automatic translation.
"""

from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime, Boolean, text
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base

class Message(Base):
    """
    Message model representing communication between matched users.
    
    Messages can be text-based or voice-based, and support automatic
    translation for users speaking different languages.
    """
    __tablename__ = "messages"
    
    # Primary key
    id = Column(Integer, primary_key=True, index=True)
    
    # Foreign keys - link message to match and users
    match_id = Column(Integer, ForeignKey("matches.id"), nullable=False)  # Match this message belongs to
    sender_id = Column(Integer, ForeignKey("users.id"), nullable=False)  # User who sent the message
    receiver_id = Column(Integer, ForeignKey("users.id"), nullable=False)  # User who receives the message
    
    # Message content
    message_text = Column(Text)  # Original message text (if text message)
    message_type = Column(String(20), default="text")  # Type: 'text', 'voice', or 'system'
    
    # Translation support - for cross-language communication
    translated_text = Column(Text)  # Translated version of the message
    language_code = Column(String(10))  # Language code of the original message (e.g., 'en', 'es')
    
    # Voice message support
    voice_file_url = Column(String(500))  # URL to stored voice file (if voice message)
    
    # Message status
    read = Column(Boolean, default=False)  # Whether the receiver has read the message
    
    # Timestamp
    created_at = Column(DateTime(), server_default=text('CURRENT_TIMESTAMP'))  # When message was created
    
    # Relationships - SQLAlchemy relationships for easy access to related objects
    match = relationship("Match", backref="messages")  # Link to the Match object
    sender = relationship("User", foreign_keys=[sender_id], backref="sent_messages")  # Link to sender User
    receiver = relationship("User", foreign_keys=[receiver_id], backref="received_messages")  # Link to receiver User
    
    def __repr__(self):
        """String representation of Message object for debugging"""
        return f"<Message(id={self.id}, match_id={self.match_id}, type={self.message_type})>"

