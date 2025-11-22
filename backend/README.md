# FlightBuddy Backend API

FastAPI backend for the FlightBuddy platform.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Create `.env` file from `.env.example`:
```bash
cp .env.example .env
```

3. Update `.env` with your configuration:
   - Database URL
   - JWT secret key
   - Twilio credentials (for SMS)
   - Google Cloud credentials (for translation)

4. Initialize database:
```bash
alembic upgrade head
```

5. Run the server:
```bash
uvicorn app.main:app --reload
```

API will be available at `http://localhost:8000`

API documentation at `http://localhost:8000/docs`

## Database Migrations

Create a new migration:
```bash
alembic revision --autogenerate -m "description"
```

Apply migrations:
```bash
alembic upgrade head
```

## Project Structure

```
backend/
├── app/
│   ├── api/
│   │   └── v1/
│   │       ├── endpoints/  # API endpoints
│   │       └── api.py      # Router configuration
│   ├── core/
│   │   ├── config.py       # Settings
│   │   ├── database.py     # Database connection
│   │   └── security.py     # Authentication utilities
│   ├── models/             # SQLAlchemy models
│   ├── schemas/            # Pydantic schemas
│   └── services/           # Business logic services
├── alembic/                # Database migrations
└── requirements.txt
```

