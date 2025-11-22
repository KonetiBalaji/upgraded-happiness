from typing import Optional
import os
from app.core.config import settings

class VoiceService:
    """Service for voice message processing"""
    
    def __init__(self):
        self.project_id = settings.GOOGLE_CLOUD_PROJECT_ID
        self.use_google = bool(self.project_id and os.path.exists(settings.GOOGLE_APPLICATION_CREDENTIALS))
    
    def speech_to_text(self, audio_file_path: str, language_code: str = "en-US") -> Optional[str]:
        """
        Convert speech to text
        Returns transcribed text or None on error
        """
        if not self.use_google:
            return None
        
        try:
            from google.cloud import speech
            client = speech.SpeechClient()
            
            with open(audio_file_path, "rb") as audio_file:
                content = audio_file.read()
            
            audio = speech.RecognitionAudio(content=content)
            config = speech.RecognitionConfig(
                encoding=speech.RecognitionConfig.AudioEncoding.WEBM_OPUS,
                sample_rate_hertz=48000,
                language_code=language_code,
            )
            
            response = client.recognize(config=config, audio=audio)
            
            if response.results:
                return response.results[0].alternatives[0].transcript
            return None
        except Exception as e:
            print(f"Speech-to-text error: {e}")
            return None
    
    def text_to_speech(self, text: str, language_code: str = "en-US", output_file: str = None) -> Optional[str]:
        """
        Convert text to speech
        Returns path to audio file or None on error
        """
        if not self.use_google:
            return None
        
        try:
            from google.cloud import texttospeech
            client = texttospeech.TextToSpeechClient()
            
            synthesis_input = texttospeech.SynthesisInput(text=text)
            voice = texttospeech.VoiceSelectionParams(
                language_code=language_code,
                ssml_gender=texttospeech.SsmlVoiceGender.NEUTRAL
            )
            audio_config = texttospeech.AudioConfig(
                audio_encoding=texttospeech.AudioEncoding.MP3
            )
            
            response = client.synthesize_speech(
                input=synthesis_input, voice=voice, audio_config=audio_config
            )
            
            if output_file:
                with open(output_file, "wb") as out:
                    out.write(response.audio_content)
                return output_file
            return None
        except Exception as e:
            print(f"Text-to-speech error: {e}")
            return None

