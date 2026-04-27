# Detailed Setup Instructions

## Prerequisites

- Python 3.12+ (recommended: install via `uv python install 3.12`)
- [uv](https://docs.astral.sh/uv/) package manager

## Step-by-Step Setup

### 1. Initialize Project

```bash
# If starting fresh (not forking)
uv init fastapi-starter --python 3.12
cd fastapi-starter

# Copy all files from this template
```

### 2. Install Dependencies

```bash
uv sync
```

This installs all dependencies defined in `pyproject.toml`.

### 3. Configure Environment

```bash
cp .env.example .env
```

Edit `.env` with your settings:

```bash
# Required
SECRET_KEY=your-secret-key-here  # Generate: openssl rand -hex 32

# Optional (defaults work for local dev)
DATABASE_URL=sqlite+aiosqlite:///./app.db
UPLOAD_DIR=uploads
MAX_UPLOAD_SIZE=10485760
ALLOWED_EXTENSIONS=png,jpg,jpeg,gif,pdf,txt,csv
CORS_ORIGINS=*
```

### 4. Run Development Server

```bash
uv run uvicorn app.main:app --reload
```

Server starts at `http://localhost:8000`

### 5. Access API Documentation

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### 6. Test the API

```bash
# Register a user
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password123"}'

# Login
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password123"}'

# Use the access_token to access protected routes
curl http://localhost:8000/api/v1/auth/me \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### 7. Run Tests

```bash
uv run pytest -v
```

### 8. Using Docker (Alternative)

```bash
docker-compose up --build
```

This starts the API with a PostgreSQL database.

## Switching to PostgreSQL

1. Install PostgreSQL locally or use Docker
2. Update `.env`:

```bash
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/dbname
```

3. Install asyncpg: `uv add asyncpg`
4. Run migrations (if using Alembic): `uv run alembic upgrade head`

## Next Steps After Setup

1. Fork this repo for each new project
2. Customize the models in `app/auth/models.py` and `app/users/`
3. Add new routers in `app/api/v1/router.py`
4. Add business logic in `services/` modules
5. Update tests in `tests/`

## Troubleshooting

**Database errors**: Delete `app.db` and restart server to recreate tables.

**Import errors**: Ensure you're running from the project root directory.

**Port already in use**: Change port with `--port 8001` flag.
