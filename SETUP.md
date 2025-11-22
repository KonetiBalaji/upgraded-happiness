# FlightBuddy Setup Guide

Complete setup instructions for the FlightBuddy platform.

## Prerequisites

- Python 3.9+
- Node.js 18+
- PostgreSQL 12+
- Redis (optional, for caching)

## Backend Setup

### 1. Install Python Dependencies

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Database Setup

**Option A: SQLite (Quick Start - Recommended for Development)**

Update `.env` file:

```bash
cp .env.example .env
```

Edit `.env` with SQLite:

```
DATABASE_URL=sqlite:///./flightbuddy.db
SECRET_KEY=your-secret-key-here-generate-with-openssl-rand-hex-32
```

**Option B: PostgreSQL (Production)**

Create a PostgreSQL database:

```sql
CREATE DATABASE flightbuddy;
```

Edit `.env`:

```
DATABASE_URL=postgresql://username:password@localhost:5432/flightbuddy
SECRET_KEY=your-secret-key-here-generate-with-openssl-rand-hex-32
```

### 3. Initialize Database

**For SQLite (Recommended):**
```bash
python scripts/init_db.py
```

**For PostgreSQL:**
```bash
alembic upgrade head
python scripts/seed_rewards.py
```

### 4. Verify Setup

```bash
python scripts/verify_setup.py
```

### 5. Start Backend Server

```bash
python run.py
# OR
uvicorn app.main:app --reload
```

Backend will run on `http://localhost:8000`

## Frontend Setup

### 1. Install Dependencies

```bash
cd frontend
npm install
```

### 2. Start Development Server

```bash
npm run dev
```

Frontend will run on `http://localhost:3000`

## Optional Services Setup

### Twilio (SMS Notifications)

1. Sign up at https://www.twilio.com
2. Get Account SID and Auth Token
3. Add to `.env`:
   ```
   TWILIO_ACCOUNT_SID=your-account-sid
   TWILIO_AUTH_TOKEN=your-auth-token
   TWILIO_PHONE_NUMBER=+1234567890
   ```

### Google Cloud (Translation & Speech)

1. Create a project at https://console.cloud.google.com
2. Enable Translation API and Speech-to-Text API
3. Create a service account and download JSON key
4. Add to `.env`:
   ```
   GOOGLE_CLOUD_PROJECT_ID=your-project-id
   GOOGLE_APPLICATION_CREDENTIALS=path/to/service-account-key.json
   ```

## Testing the Setup

### Automated Tests

1. **Test API endpoints:**
   ```bash
   python scripts/test_api.py
   ```

2. **Test matching algorithm:**
   ```bash
   python scripts/test_matching.py
   ```

### Manual Testing

1. **Register a user:**
   - Go to `http://localhost:3000/register`
   - Create an account with role "seeker" or "helper"

2. **Add a PNR:**
   - Login and go to "My PNRs"
   - Add a PNR with flight details

3. **Check for matches:**
   - Go to "Matches" page
   - If another user has a matching PNR, it will appear here

4. **Test chat:**
   - Accept a match
   - Open chat and send messages

## API Documentation

Once backend is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Troubleshooting

### Database Connection Error
- Check PostgreSQL is running
- Verify DATABASE_URL in `.env`
- Ensure database exists

### Migration Errors
- Drop and recreate database if needed
- Check Alembic version table

### Frontend Not Connecting to Backend
- Verify backend is running on port 8000
- Check CORS settings in `backend/app/core/config.py`
- Verify proxy settings in `frontend/vite.config.ts`

## Production Deployment

1. Set `ENVIRONMENT=production` in `.env`
2. Use a production WSGI server (e.g., Gunicorn)
3. Set up proper SSL certificates
4. Configure production database
5. Set up environment variables securely
6. Build frontend: `npm run build`
7. Serve static files through a web server (Nginx)

## Security Checklist

- [ ] Change SECRET_KEY to a strong random value
- [ ] Use strong database passwords
- [ ] Enable HTTPS in production
- [ ] Set up rate limiting
- [ ] Configure CORS properly
- [ ] Use environment variables for secrets
- [ ] Enable database backups
- [ ] Set up monitoring and logging

