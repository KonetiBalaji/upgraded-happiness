"""
Application Configuration Settings

This module defines all configuration settings for the FlightBuddy application.
Settings are loaded from environment variables via a .env file using Pydantic.
"""

from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    All sensitive values should be set in .env file.
    """
    
    # Database configuration - connection string for SQLAlchemy
    DATABASE_URL: str
    
    # Redis configuration - used for caching and session management
    REDIS_URL: str = "redis://localhost:6379"
    
    # JWT (JSON Web Token) configuration for authentication
    SECRET_KEY: str  # Secret key for signing JWT tokens (must be secure)
    ALGORITHM: str = "HS256"  # Algorithm used for JWT signing
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30  # Access token validity period
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7  # Refresh token validity period
    
    # Twilio SMS service configuration - for sending SMS notifications
    TWILIO_ACCOUNT_SID: str = ""
    TWILIO_AUTH_TOKEN: str = ""
    TWILIO_PHONE_NUMBER: str = ""
    
    # Google Cloud configuration - for translation and voice services
    GOOGLE_CLOUD_PROJECT_ID: str = ""
    GOOGLE_APPLICATION_CREDENTIALS: str = ""  # Path to service account JSON
    
    # Application environment settings
    ENVIRONMENT: str = "development"  # 'development', 'staging', or 'production'
    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:5173"]  # Allowed frontend origins
    
    class Config:
        """Pydantic configuration"""
        env_file = ".env"  # Load variables from .env file
        case_sensitive = True  # Environment variable names are case-sensitive

# Global settings instance - import this in other modules
settings = Settings()

