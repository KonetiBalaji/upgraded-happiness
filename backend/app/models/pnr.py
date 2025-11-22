"""
PNR (Passenger Name Record) Model

This module defines the PNR database model for storing flight booking
information. PNRs are used to match seekers with helpers on the same
or overlapping flights.
"""

from sqlalchemy import Column, Integer, String, Date, Time, ForeignKey, DateTime, text
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base

class PNR(Base):
    """
    PNR model representing a flight booking/Passenger Name Record.
    
    Contains flight details including origin, destination, dates, times,
    and passenger information. Used for matching users on the same flights.
    """
    __tablename__ = "pnrs"
    
    # Primary key
    id = Column(Integer, primary_key=True, index=True)
    
    # Foreign key - link to user who owns this PNR
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # PNR and flight identification
    pnr_number = Column(String(20), nullable=False, index=True)  # Unique booking reference number
    airline_code = Column(String(10))  # Airline IATA code (e.g., 'AA', 'DL')
    flight_number = Column(String(20))  # Flight number (e.g., 'AA123')
    
    # Flight route information
    origin_airport = Column(String(10), nullable=False)  # Origin airport IATA code (e.g., 'JFK')
    destination_airport = Column(String(10), nullable=False)  # Destination airport IATA code (e.g., 'LAX')
    
    # Flight timing
    departure_date = Column(Date, nullable=False)  # Departure date
    departure_time = Column(Time)  # Departure time
    arrival_date = Column(Date)  # Arrival date
    arrival_time = Column(Time)  # Arrival time
    
    # Passenger information
    passenger_name = Column(String(255))  # Name of passenger on booking
    seat_number = Column(String(10))  # Seat assignment (e.g., '12A')
    
    # Verification status
    verified_status = Column(String(20), default="pending")  # Status: 'pending', 'verified', 'rejected'
    
    # Timestamp
    created_at = Column(DateTime(), server_default=text('CURRENT_TIMESTAMP'))  # When PNR was added
    
    # Relationships - SQLAlchemy relationship for easy access to user
    user = relationship("User", backref="pnrs")  # Link to the User who owns this PNR
    
    def __repr__(self):
        """String representation of PNR object for debugging"""
        return f"<PNR(id={self.id}, pnr_number={self.pnr_number}, origin={self.origin_airport}, dest={self.destination_airport})>"

