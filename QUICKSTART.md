# FlightBuddy Quick Start Guide

Get FlightBuddy up and running in 5 minutes!

## Prerequisites

- Python 3.9+
- Node.js 18+
- SQLite (included with Python)

## Step 1: Backend Setup (2 minutes)

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file with SQLite
cat > .env << EOF
DATABASE_URL=sqlite:///./flightbuddy.db
SECRET_KEY=$(python -c "import secrets; print(secrets.token_hex(32))")
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7
ENVIRONMENT=development
CORS_ORIGINS=http://localhost:3000,http://localhost:5173
EOF

# Initialize database
python scripts/init_db.py

# Start server
python run.py
```

Backend will be running at `http://localhost:8000`

## Step 2: Frontend Setup (2 minutes)

Open a new terminal:

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Frontend will be running at `http://localhost:3000`

## Step 3: Test It! (1 minute)

### Option A: Automated Tests

```bash
# In backend directory
python scripts/test_api.py
```

### Option B: Manual Test

1. Open `http://localhost:3000`
2. Click "Sign up"
3. Create an account:
   - Email: `test@example.com`
   - Role: "I can help" or "I need help"
   - Select languages
4. Login
5. Add a PNR:
   - PNR: `ABC123`
   - Origin: `BLR`
   - Destination: `DXB`
   - Date: Any future date
6. Check "Matches" page

## What's Working?

✅ User registration and authentication  
✅ PNR management  
✅ PNR matching algorithm  
✅ Real-time chat (basic)  
✅ Rewards system  
✅ Points management  
✅ Fraud prevention (rate limiting)  

## Next Steps

1. **Add more PNRs** to test matching
2. **Create multiple users** to see matches
3. **Test chat** between matched users
4. **Check rewards** in the Rewards page

## Troubleshooting

### Backend won't start
- Check if port 8000 is available
- Verify `.env` file exists
- Run `python scripts/verify_setup.py`

### Frontend won't start
- Check if port 3000 is available
- Verify `npm install` completed
- Check browser console for errors

### Database errors
- Delete `flightbuddy.db` and run `python scripts/init_db.py` again
- Check file permissions

## API Documentation

Once backend is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Production Deployment

See `DEPLOYMENT.md` for production deployment instructions.

