"""
API Router Configuration

This module aggregates all API endpoint routers and mounts them
under the /api/v1 prefix. This is the main router included in the FastAPI app.
"""

from fastapi import APIRouter
from app.api.v1.endpoints import auth, users, pnrs, matches, messages, rewards, websocket, voice, journey

# Main API router - all endpoints will be prefixed with /api/v1
api_router = APIRouter()

# Mount all endpoint routers with their respective prefixes and tags
# Tags are used for API documentation grouping in Swagger UI

# Authentication endpoints - login, register, token refresh
api_router.include_router(auth.router, prefix="/auth", tags=["authentication"])

# User management endpoints - profile, user information
api_router.include_router(users.router, prefix="/users", tags=["users"])

# PNR (Passenger Name Record) endpoints - flight booking management
api_router.include_router(pnrs.router, prefix="/pnrs", tags=["pnrs"])

# Match endpoints - finding and managing matches between seekers and helpers
api_router.include_router(matches.router, prefix="/matches", tags=["matches"])

# Message endpoints - chat/messaging between matched users
api_router.include_router(messages.router, prefix="/messages", tags=["messages"])

# Rewards endpoints - points system and rewards management
api_router.include_router(rewards.router, prefix="/rewards", tags=["rewards"])

# Voice message endpoints - voice recording and playback
api_router.include_router(voice.router, prefix="/voice", tags=["voice"])

# Journey endpoints - journey tracking and assistance
api_router.include_router(journey.router, prefix="/journey", tags=["journey"])

# WebSocket endpoints - real-time communication
api_router.include_router(websocket.router, tags=["websocket"])

