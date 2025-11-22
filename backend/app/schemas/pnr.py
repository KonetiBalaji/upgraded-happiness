from pydantic import BaseModel
from typing import Optional
from datetime import date, time, datetime

class PNRCreate(BaseModel):
    pnr_number: str
    airline_code: Optional[str] = None
    flight_number: Optional[str] = None
    origin_airport: str
    destination_airport: str
    departure_date: date
    departure_time: Optional[time] = None
    arrival_date: Optional[date] = None
    arrival_time: Optional[time] = None
    passenger_name: Optional[str] = None
    seat_number: Optional[str] = None

class PNRResponse(BaseModel):
    id: int
    user_id: int
    pnr_number: str
    airline_code: Optional[str]
    flight_number: Optional[str]
    origin_airport: str
    destination_airport: str
    departure_date: date
    departure_time: Optional[time]
    arrival_date: Optional[date]
    arrival_time: Optional[time]
    passenger_name: Optional[str]
    seat_number: Optional[str]
    verified_status: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class PNRMatchResponse(BaseModel):
    pnr: PNRResponse
    match_score: int
    match_type: str
    matched_legs: Optional[str] = None

