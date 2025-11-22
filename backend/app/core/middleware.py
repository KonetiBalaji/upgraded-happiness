"""
Rate Limiting Middleware

This module implements rate limiting to prevent API abuse by limiting
the number of requests per IP address within a time period.
"""

from fastapi import Request, status
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.types import ASGIApp
import time
from collections import defaultdict

class RateLimitMiddleware(BaseHTTPMiddleware):
    """
    Rate limiting middleware to prevent API abuse.
    
    Tracks requests per client IP address and blocks requests that exceed
    the specified limit within the time period.
    """
    
    def __init__(self, app: ASGIApp, calls: int = 100, period: int = 60):
        """
        Initialize rate limiting middleware.
        
        Args:
            app: The ASGI application
            calls: Maximum number of requests allowed per period (default: 100)
            period: Time period in seconds (default: 60)
        """
        super().__init__(app)
        self.calls = calls  # Maximum requests allowed
        self.period = period  # Time window in seconds
        self.clients = defaultdict(list)  # Track requests per IP: {ip: [timestamps]}
    
    async def dispatch(self, request: Request, call_next):
        """
        Process each request and enforce rate limiting.
        
        Args:
            request: The incoming HTTP request
            call_next: Function to call the next middleware/route handler
            
        Returns:
            Response: Either the normal response or 429 Too Many Requests error
        """
        # Get client IP address for rate limiting
        client_ip = request.client.host if request.client else "unknown"
        now = time.time()
        
        # Clean old entries - remove timestamps outside the time window
        # This prevents memory from growing indefinitely
        self.clients[client_ip] = [
            timestamp for timestamp in self.clients[client_ip]
            if now - timestamp < self.period
        ]
        
        # Check if client has exceeded rate limit
        if len(self.clients[client_ip]) >= self.calls:
            return JSONResponse(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                content={"detail": "Rate limit exceeded"}
            )
        
        # Record this request timestamp
        self.clients[client_ip].append(now)
        
        # Process the request normally
        response = await call_next(request)
        return response

