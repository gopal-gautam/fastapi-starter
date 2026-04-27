# FastAPI Starter

A production-ready FastAPI template with authentication, file uploads, and testing built in.

## Features

- **FastAPI** with async/await throughout
- **JWT Authentication** - Register, login, protected routes
- **File Uploads** with validation (type/size checks)
- **SQLAlchemy** async ORM with SQLite (dev) / PostgreSQL (prod) support
- **Pydantic v2** settings management via environment variables
- **CORS** configured for frontend integration
- **Structured Error Handling** with consistent JSON responses
- **Test Suite** with pytest + httpx async client
- **Docker Ready** with docker-compose for local dev
- **API Docs** - Swagger UI at `/docs`, ReDoc at `/redoc`

## Quick Start

```bash
# Clone or fork this repo
cd fastapi-starter

# Install dependencies (requires uv)
uv sync

# Copy environment file
cp .env.example .env

# Run the server
uv run uvicorn app.main:app --reload

# Visit http://localhost:8000/docs
```

## Project Structure

```
app/
├── api/v1/          # API versioning router
├── auth/            # Authentication module
├── users/           # User management
├── uploads/         # File upload handling
├── core/            # Security, middleware, exceptions
├── db/              # Database setup
└── models/          # Base models
```

## API Endpoints

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/health` | Health check | No |
| POST | `/api/v1/auth/register` | Register user | No |
| POST | `/api/v1/auth/login` | Login user | No |
| GET | `/api/v1/auth/me` | Get current user | Yes |
| GET | `/api/v1/users/me` | Get profile | Yes |
| PUT | `/api/v1/users/me` | Update profile | Yes |
| DELETE | `/api/v1/users/me` | Delete account | Yes |
| POST | `/api/v1/uploads/` | Upload file | Yes |

## Running Tests

```bash
uv run pytest
```

## Docker

```bash
docker-compose up --build
```

## Environment Variables

See `.env.example` for all configuration options.

## License

MIT
