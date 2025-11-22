# FlightBuddy Deployment Guide

## Quick Start (Development)

### 1. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env with your settings (use SQLite for quick start)

# Initialize database
python scripts/init_db.py

# Verify setup
python scripts/verify_setup.py

# Start server
python run.py
```

### 2. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

### 3. Test Everything

```bash
# In backend directory
python scripts/test_api.py
python scripts/test_matching.py
```

## Production Deployment

### Backend Deployment (AWS/GCP/Heroku)

#### Option 1: Using Gunicorn (Recommended)

1. Install Gunicorn:
```bash
pip install gunicorn
```

2. Create `gunicorn_config.py`:
```python
bind = "0.0.0.0:8000"
workers = 4
worker_class = "uvicorn.workers.UvicornWorker"
timeout = 120
keepalive = 5
```

3. Run with Gunicorn:
```bash
gunicorn app.main:app -c gunicorn_config.py
```

#### Option 2: Using Docker

1. Create `Dockerfile`:
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["gunicorn", "app.main:app", "-c", "gunicorn_config.py"]
```

2. Build and run:
```bash
docker build -t flightbuddy-backend .
docker run -p 8000:8000 --env-file .env flightbuddy-backend
```

### Frontend Deployment (Vercel/Netlify)

#### Vercel Deployment

1. Install Vercel CLI:
```bash
npm i -g vercel
```

2. Deploy:
```bash
cd frontend
vercel
```

3. Set environment variables in Vercel dashboard:
   - `VITE_API_URL` = your backend URL

#### Netlify Deployment

1. Build the project:
```bash
cd frontend
npm run build
```

2. Deploy `dist` folder to Netlify

3. Set environment variables in Netlify dashboard

### Database Setup (Production)

#### PostgreSQL on AWS RDS

1. Create RDS PostgreSQL instance
2. Update `DATABASE_URL` in `.env`:
```
DATABASE_URL=postgresql://user:password@rds-endpoint:5432/flightbuddy
```

3. Run migrations:
```bash
alembic upgrade head
python scripts/seed_rewards.py
```

### Environment Variables (Production)

Required environment variables:

```bash
# Database
DATABASE_URL=postgresql://user:password@host:5432/flightbuddy

# Security
SECRET_KEY=<generate-strong-random-key>
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Twilio (SMS)
TWILIO_ACCOUNT_SID=your-account-sid
TWILIO_AUTH_TOKEN=your-auth-token
TWILIO_PHONE_NUMBER=+1234567890

# Google Cloud (Translation & Speech)
GOOGLE_CLOUD_PROJECT_ID=your-project-id
GOOGLE_APPLICATION_CREDENTIALS=/path/to/service-account-key.json

# CORS
CORS_ORIGINS=https://your-frontend-domain.com
```

### Security Checklist

- [ ] Use strong SECRET_KEY (generate with `openssl rand -hex 32`)
- [ ] Enable HTTPS/SSL
- [ ] Use environment variables for all secrets
- [ ] Set up proper CORS origins
- [ ] Enable database backups
- [ ] Set up monitoring and logging
- [ ] Use rate limiting in production
- [ ] Enable database connection pooling
- [ ] Set up error tracking (Sentry, etc.)

### Monitoring

1. **Application Monitoring:**
   - Set up Sentry for error tracking
   - Use CloudWatch/Stackdriver for logs
   - Monitor API response times

2. **Database Monitoring:**
   - Monitor connection pool usage
   - Track query performance
   - Set up alerts for slow queries

3. **Health Checks:**
   - Set up health check endpoint monitoring
   - Monitor `/health` endpoint
   - Set up uptime monitoring

### Scaling Considerations

1. **Database:**
   - Use connection pooling
   - Consider read replicas for heavy read workloads
   - Implement database indexing for frequently queried fields

2. **Application:**
   - Use multiple worker processes (Gunicorn)
   - Consider horizontal scaling with load balancer
   - Cache frequently accessed data (Redis)

3. **File Storage:**
   - Use S3/CloudStorage for voice files
   - Implement CDN for static assets

### Backup Strategy

1. **Database Backups:**
   - Daily automated backups
   - Point-in-time recovery enabled
   - Test restore procedures regularly

2. **Application Backups:**
   - Version control (Git)
   - Environment configuration backup
   - Secrets management (AWS Secrets Manager, etc.)

## Troubleshooting

### Database Connection Issues

- Verify DATABASE_URL format
- Check firewall rules
- Verify database credentials
- Check connection pool settings

### API Not Responding

- Check server logs
- Verify environment variables
- Check database connectivity
- Verify CORS settings

### Frontend Not Loading

- Check API URL configuration
- Verify CORS settings on backend
- Check browser console for errors
- Verify build process completed

## Support

For issues or questions, check:
- API Documentation: `http://your-backend-url/docs`
- Project README.md
- SETUP.md for setup instructions

