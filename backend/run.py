"""
FastAPI Server Runner

This script starts the FlightBuddy FastAPI application server.
Run this file to start the development server with auto-reload enabled.
"""

import uvicorn

if __name__ == "__main__":
    # Start the FastAPI application using uvicorn ASGI server
    # - host="0.0.0.0": Listen on all network interfaces (accessible from other devices)
    # - port=8000: Server will run on port 8000
    # - reload=True: Enable auto-reload on code changes (development mode)
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )

