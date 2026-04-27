# Deployment Guide

## Prerequisites

- PostgreSQL database
- Python 3.12+ or Docker
- Environment variables configured

## Option 1: Deploy to Railway

1. Fork this repo
2. Create new project on [Railway](https://railway.app)
3. Connect GitHub repo
4. Add PostgreSQL plugin
5. Set environment variables:
   - `SECRET_KEY` - Generate with `openssl rand -hex 32`
   - `DATABASE_URL` - Railway auto-sets this
   - `ALGORITHM` - HS256
   - `ACCESS_TOKEN_EXPIRE_MINUTES` - 30
6. Deploy

## Option 2: Deploy to Render

1. Fork this repo
2. Create new Web Service on [Render](https://render.com)
3. Connect GitHub repo
4. Use these settings:
   - **Build Command**: `pip install -e .`
   - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
5. Add PostgreSQL database
6. Set environment variables (same as Railway)

## Option 3: Deploy with Docker

```bash
# Build image
docker build -t fastapi-starter .

# Run with env vars
docker run -d \
  -p 8000:8000 \
  -e SECRET_KEY=your-secret-key \
  -e DATABASE_URL=postgresql+asyncpg://user:pass@host/db \
  fastapi-starter
```

## Option 4: Fly.io

```bash
# Install flyctl
curl -L https://fly.io/install.sh | sh

# Launch
fly launch

# Set secrets
fly secrets set SECRET_KEY=your-secret-key
fly secrets set DATABASE_URL=your-db-url

# Deploy
fly deploy
```

## Production Checklist

- [ ] Change `SECRET_KEY` to a secure random value
- [ ] Use PostgreSQL for database
- [ ] Set `CORS_ORIGINS` to your frontend domain
- [ ] Enable HTTPS (Fly.io/Railway/Render do this automatically)
- [ ] Set up database backups
- [ ] Configure logging (Sentry, etc.)
- [ ] Rate limiting (consider slowapi)

## Environment Variables for Production

```bash
SECRET_KEY=super-secure-random-key
DATABASE_URL=postgresql+asyncpg://user:pass@host:5432/dbname
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
UPLOAD_DIR=/app/uploads
MAX_UPLOAD_SIZE=10485760
ALLOWED_EXTENSIONS=png,jpg,jpeg,gif,pdf,txt,csv
CORS_ORIGINS=https://yourdomain.com
```
