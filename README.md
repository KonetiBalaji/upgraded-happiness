# FlightBuddy Platform

A platform connecting elderly travelers from India to the US with fellow passengers who can provide assistance during their journey.

## Features

- **PNR Matching**: Multi-leg journey matching algorithm
- **Multi-language Support**: Translation for Telugu, Hindi, English, and more
- **Real-time Chat**: WebSocket-based messaging with automatic translation
- **Voice Messages**: Speech-to-text and text-to-speech for low-literacy users
- **Reward System**: Points-based rewards for helpers
- **Fraud Prevention**: Rate limiting, PNR verification, trust scores
- **SMS Notifications**: Twilio integration for match notifications

## Project Structure

```
.
├── backend/          # FastAPI backend
│   ├── app/
│   │   ├── api/      # API endpoints
│   │   ├── core/     # Configuration, database, security
│   │   ├── models/   # SQLAlchemy models
│   │   ├── schemas/  # Pydantic schemas
│   │   └── services/ # Business logic
│   └── alembic/      # Database migrations
│
└── frontend/         # React frontend
    └── src/
        ├── components/
        ├── pages/
        ├── contexts/
        └── services/
```

## Quick Start

**🚀 For fastest setup, see [QUICKSTART.md](QUICKSTART.md)**

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create `.env` file:
```bash
cp .env.example .env
# Edit .env with your configuration
# For quick start, use: DATABASE_URL=sqlite:///./flightbuddy.db
```

5. Initialize database:
```bash
# For SQLite (quick start)
python scripts/init_db.py

# For PostgreSQL
alembic upgrade head
python scripts/seed_rewards.py
```

6. Verify setup:
```bash
python scripts/verify_setup.py
```

7. Run server:
```bash
python run.py
# OR
uvicorn app.main:app --reload
```

Backend API: `http://localhost:8000`
API Docs: `http://localhost:8000/docs`

## Testing

Run automated tests:
```bash
# Test API endpoints
python scripts/test_api.py

# Test matching algorithm
python scripts/test_matching.py
```

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start development server:
```bash
npm run dev
```

Frontend: `http://localhost:3000`

## Environment Variables

### Backend (.env)

**Required:**
- `DATABASE_URL`: Database connection string (SQLite: `sqlite:///./flightbuddy.db` or PostgreSQL)
- `SECRET_KEY`: JWT secret key (generate with: `python -c "import secrets; print(secrets.token_hex(32))"`)

**Optional (for full features):**
- `TWILIO_ACCOUNT_SID`: Twilio account SID (for SMS)
- `TWILIO_AUTH_TOKEN`: Twilio auth token
- `TWILIO_PHONE_NUMBER`: Twilio phone number
- `GOOGLE_CLOUD_PROJECT_ID`: Google Cloud project ID (for translation)
- `GOOGLE_APPLICATION_CREDENTIALS`: Path to service account key

## Database Schema

Key tables:
- `users`: User accounts and profiles
- `pnrs`: Flight PNR information
- `matches`: Matched PNR pairs
- `messages`: Chat messages
- `points_transactions`: Points history
- `rewards`: Reward catalog

## API Endpoints

- `POST /api/v1/auth/register` - User registration
- `POST /api/v1/auth/login` - User login
- `GET /api/v1/auth/me` - Get current user
- `POST /api/v1/pnrs` - Add PNR
- `GET /api/v1/pnrs` - Get user PNRs
- `GET /api/v1/matches` - Get matches
- `POST /api/v1/matches/{id}/accept` - Accept match
- `POST /api/v1/messages` - Send message
- `GET /api/v1/messages/match/{id}` - Get match messages
- `GET /api/v1/rewards/catalog` - Get rewards
- `POST /api/v1/rewards/redeem/{id}` - Redeem reward

## PNR Matching Algorithm

The matching algorithm:
1. Builds journey graphs for each user
2. Matches legs by origin, destination, and date
3. Calculates match scores based on:
   - Same flight number (+10 points)
   - Same date (+5 points)
   - Same origin-destination (+3 points)
   - Same airline (+2 points)
   - Time proximity (+1 point)
4. Ensures language compatibility (helper must speak seeker's language)
5. Prioritizes end-to-end journey matches

## Security Features

- JWT-based authentication
- Rate limiting (5 PNRs per day)
- PNR format validation
- Duplicate PNR detection
- Trust score system
- Password hashing (bcrypt)

## Documentation

- **[QUICKSTART.md](QUICKSTART.md)** - Get started in 5 minutes
- **[SETUP.md](SETUP.md)** - Detailed setup instructions
- **[DEPLOYMENT.md](DEPLOYMENT.md)** - Production deployment guide
- **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Complete feature overview

## Status

✅ **All core features implemented and tested!**

- ✅ Database schema created
- ✅ Authentication system working
- ✅ PNR matching MVP complete
- ✅ Communication features implemented
- ✅ Fraud prevention active
- ✅ Ready for deployment and testing

## License

MIT

