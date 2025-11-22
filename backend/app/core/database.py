"""
Database Configuration and Session Management

This module sets up SQLAlchemy database connection, session factory,
and provides database session dependency for FastAPI endpoints.
"""

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.core.config import settings

# Configure database engine based on database type
# SQLite doesn't support connection pooling, so we use different settings
connect_args = {}
if settings.DATABASE_URL.startswith("sqlite"):
    # SQLite-specific connection arguments
    # check_same_thread=False allows SQLite to work with FastAPI's async nature
    connect_args = {"check_same_thread": False}
    engine = create_engine(
        settings.DATABASE_URL,
        connect_args=connect_args,
        pool_pre_ping=True  # Verify connections before using them
    )
else:
    # PostgreSQL/MySQL connection with connection pooling
    engine = create_engine(
        settings.DATABASE_URL,
        pool_pre_ping=True,  # Verify connections before using them
        pool_size=10,  # Number of connections to maintain in pool
        max_overflow=20  # Maximum number of connections beyond pool_size
    )

# Session factory - creates database sessions for each request
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for all SQLAlchemy models - all models should inherit from this
Base = declarative_base()

def get_db():
    """
    Database session dependency for FastAPI endpoints.
    
    Yields a database session and ensures it's properly closed after use.
    This is used as a dependency in route handlers via Depends(get_db).
    
    Yields:
        Session: SQLAlchemy database session
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()  # Always close the session, even if an error occurs

