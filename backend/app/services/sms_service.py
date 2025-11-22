from typing import Optional
from app.core.config import settings

class SMSService:
    """Service for sending SMS notifications"""
    
    def __init__(self):
        self.account_sid = settings.TWILIO_ACCOUNT_SID
        self.auth_token = settings.TWILIO_AUTH_TOKEN
        self.phone_number = settings.TWILIO_PHONE_NUMBER
        self.enabled = bool(self.account_sid and self.auth_token and self.phone_number)
    
    def send_sms(self, to_phone: str, message: str) -> bool:
        """Send SMS message"""
        if not self.enabled:
            print(f"SMS not configured. Would send to {to_phone}: {message}")
            return False
        
        try:
            from twilio.rest import Client
            client = Client(self.account_sid, self.auth_token)
            
            message = client.messages.create(
                body=message,
                from_=self.phone_number,
                to=to_phone
            )
            return message.sid is not None
        except Exception as e:
            print(f"SMS error: {e}")
            return False
    
    def send_match_notification(self, phone: str, match_info: dict, language: str = "en"):
        """Send match found notification"""
        templates = {
            "en": f"FlightBuddy: Match found! You have a potential travel companion. Score: {match_info.get('score', 0)}",
            "hi": f"FlightBuddy: मैच मिला! आपके पास एक संभावित यात्रा साथी है। स्कोर: {match_info.get('score', 0)}",
            "te": f"FlightBuddy: మ్యాచ్ కనుగొనబడింది! మీకు సంభావ్య ప్రయాణ సహచరుడు ఉన్నారు. స్కోర్: {match_info.get('score', 0)}"
        }
        
        message = templates.get(language, templates["en"])
        return self.send_sms(phone, message)

