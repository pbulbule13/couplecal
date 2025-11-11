# CoupleCal Calendar Service

FastAPI-based microservice for managing family calendars with AI-powered features.

## Features

- User authentication with JWT
- Family-based event management
- Event CRUD operations
- Multi-user event attendance
- Date-based filtering
- Async SQLAlchemy with PostgreSQL
- Redis for caching and queues

## Tech Stack

- **FastAPI 0.109+**: Modern async web framework
- **SQLAlchemy 2.0**: Async ORM
- **Alembic**: Database migrations
- **PostgreSQL 15.4**: Primary database
- **Redis 7.2**: Caching and task queues
- **Pydantic v2**: Data validation
- **JWT**: Authentication
- **Poetry**: Dependency management

## Setup

### Prerequisites

- Python 3.11+
- Docker and Docker Compose
- Poetry

### Installation

1. Install dependencies:
```bash
poetry install
```

2. Start local databases:
```bash
docker-compose up -d
```

3. Copy environment file:
```bash
cp .env.example .env
```

4. Run database migrations:
```bash
poetry run alembic upgrade head
```

5. Start the development server:
```bash
poetry run uvicorn app.main:app --reload --port 8001
```

## API Documentation

Once running, visit:
- Swagger UI: http://localhost:8001/docs
- ReDoc: http://localhost:8001/redoc

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login and get JWT token
- `GET /api/auth/me` - Get current user info

### Events
- `POST /api/events` - Create new event
- `GET /api/events` - List events (with date filters)
- `GET /api/events/{event_id}` - Get specific event
- `PUT /api/events/{event_id}` - Update event
- `DELETE /api/events/{event_id}` - Delete event

## Database Migrations

Create new migration:
```bash
poetry run alembic revision --autogenerate -m "description"
```

Apply migrations:
```bash
poetry run alembic upgrade head
```

Rollback migration:
```bash
poetry run alembic downgrade -1
```

## Development

### Running Tests
```bash
poetry run pytest
```

### Code Formatting
```bash
poetry run black app/
poetry run isort app/
```

### Type Checking
```bash
poetry run mypy app/
```

## Project Structure

```
calendar-service/
├── alembic/              # Database migrations
│   ├── versions/         # Migration files
│   └── env.py           # Alembic configuration
├── app/
│   ├── api/             # API endpoints
│   │   ├── auth.py      # Authentication routes
│   │   └── events.py    # Event routes
│   ├── core/            # Core functionality
│   │   ├── config.py    # Settings
│   │   └── security.py  # JWT and password hashing
│   ├── db/              # Database
│   │   └── database.py  # SQLAlchemy setup
│   ├── models/          # SQLAlchemy models
│   │   ├── user.py
│   │   ├── family.py
│   │   └── event.py
│   ├── schemas/         # Pydantic schemas
│   │   ├── user.py
│   │   └── event.py
│   └── main.py          # FastAPI application
├── docker-compose.yml   # Local development databases
├── pyproject.toml       # Poetry dependencies
└── .env                 # Environment variables
```

## Environment Variables

See `.env.example` for required environment variables:

- `DATABASE_URL`: PostgreSQL connection string
- `REDIS_URL`: Redis connection string
- `SECRET_KEY`: JWT secret key
- `ALGORITHM`: JWT algorithm (HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token expiration time

## License

MIT
