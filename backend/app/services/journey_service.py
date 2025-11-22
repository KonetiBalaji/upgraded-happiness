from sqlalchemy.orm import Session
from typing import List, Dict
from app.models.pnr import PNR
from app.models.match import Match
from app.services.sms_service import SMSService

class JourneyService:
    """Service for journey management and automatic instructions"""
    
    def __init__(self, db: Session):
        self.db = db
        self.sms_service = SMSService()
    
    def get_journey_instructions(self, pnr_id: int) -> List[Dict]:
        """
        Get automatic instructions for a journey leg
        Returns list of instructions based on journey stage
        """
        pnr = self.db.query(PNR).filter(PNR.id == pnr_id).first()
        if not pnr:
            return []
        
        instructions = []
        
        # Pre-flight instructions
        instructions.append({
            "stage": "pre_flight",
            "title": "Before Your Flight",
            "items": [
                "Check in online 24 hours before departure",
                "Arrive at airport 3 hours before international flights",
                "Keep your passport and tickets ready",
                "Check baggage allowance and restrictions"
            ]
        })
        
        # During flight instructions
        instructions.append({
            "stage": "during_flight",
            "title": "During Your Flight",
            "items": [
                "Keep your seatbelt fastened when seated",
                "Follow crew instructions",
                "Stay hydrated and move around periodically",
                "Note your connection gate information"
            ]
        })
        
        # Post-flight instructions
        instructions.append({
            "stage": "post_flight",
            "title": "After Landing",
            "items": [
                "Follow signs to immigration",
                "Have your documents ready",
                "Collect your baggage from the carousel",
                "Look for your helper at the meeting point"
            ]
        })
        
        return instructions
    
    def send_journey_reminder(self, match_id: int, hours_before: int = 24):
        """
        Send SMS reminder to helper before journey
        """
        match = self.db.query(Match).filter(Match.id == match_id).first()
        if not match or match.status != "accepted":
            return
        
        helper_pnr = match.helper_pnr
        seeker_pnr = match.seeker_pnr
        
        # Get helper's phone
        helper = helper_pnr.user
        
        message = f"FlightBuddy Reminder: Your assistance is scheduled in {hours_before} hours. Flight: {seeker_pnr.origin_airport} to {seeker_pnr.destination_airport} on {seeker_pnr.departure_date}"
        
        self.sms_service.send_sms(helper.phone, message)
    
    def get_leg_to_leg_matches(self, user_id: int) -> Dict:
        """
        Get all leg-to-leg matches for a user's journey
        Returns organized matches by journey leg
        """
        user_pnrs = self.db.query(PNR).filter(PNR.user_id == user_id).order_by(
            PNR.departure_date, PNR.departure_time
        ).all()
        
        leg_matches = {}
        
        for pnr in user_pnrs:
            matches = self.db.query(Match).filter(
                (Match.seeker_pnr_id == pnr.id) | (Match.helper_pnr_id == pnr.id)
            ).filter(Match.status == "accepted").all()
            
            leg_key = f"{pnr.origin_airport}-{pnr.destination_airport}"
            leg_matches[leg_key] = {
                "pnr": pnr,
                "matches": matches,
                "instructions": self.get_journey_instructions(pnr.id)
            }
        
        return leg_matches

