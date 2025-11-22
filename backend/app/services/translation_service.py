from typing import Optional
import os
from app.core.config import settings

class TranslationService:
    """Service for text translation"""
    
    def __init__(self):
        self.project_id = settings.GOOGLE_CLOUD_PROJECT_ID
        self.use_google = bool(self.project_id and os.path.exists(settings.GOOGLE_APPLICATION_CREDENTIALS))
    
    def translate(self, text: str, target_language: str, source_language: Optional[str] = None) -> str:
        """
        Translate text to target language
        Falls back to simple return if translation service not configured
        """
        if not self.use_google:
            # Fallback: return original text if translation not configured
            return text
        
        try:
            from google.cloud import translate_v2 as translate
            translate_client = translate.Client()
            
            result = translate_client.translate(
                text,
                target_language=target_language,
                source_language=source_language
            )
            return result['translatedText']
        except Exception as e:
            # Log error and return original text
            print(f"Translation error: {e}")
            return text
    
    def detect_language(self, text: str) -> Optional[str]:
        """Detect language of text"""
        if not self.use_google:
            return None
        
        try:
            from google.cloud import translate_v2 as translate
            translate_client = translate.Client()
            result = translate_client.detect_language(text)
            return result['language']
        except Exception as e:
            print(f"Language detection error: {e}")
            return None

