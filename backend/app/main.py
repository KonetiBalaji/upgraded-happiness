"""
FlightBuddy API - Main Application Entry Point

This module initializes the FastAPI application and configures middleware
for the FlightBuddy platform, which connects elderly travelers with helpers
for assistance during flights.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.middleware import RateLimitMiddleware
from app.api.v1.api import api_router

# Initialize FastAPI application with metadata
app = FastAPI(
    title="FlightBuddy API",
    description="Platform connecting elderly travelers with helpers",
    version="1.0.0"
)

# Rate limiting middleware - prevents API abuse by limiting requests per IP
# Allows 100 calls per 60 seconds per client IP address
app.add_middleware(RateLimitMiddleware, calls=100, period=60)

# CORS middleware - enables cross-origin requests from frontend applications
# Configured to allow requests from specified origins in settings
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API router - mounts all API endpoints under /api/v1 prefix
app.include_router(api_router, prefix="/api/v1")

@app.get("/")
async def root():
    """Root endpoint - returns API information"""
    return {"message": "FlightBuddy API", "version": "1.0.0"}

@app.get("/health")
async def health_check():
    """Health check endpoint - used for monitoring and load balancer checks"""
    return {"status": "healthy"}

