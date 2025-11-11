# CoupleCal - AI-Powered Family Calendar

An intelligent family scheduling and calendar management platform powered by AI. Extract events from images, add events via voice, and get smart reminders for your family.

## Features

- **Image-to-Calendar**: Extract multiple events from calendar images using AI vision (Gemini/OpenAI)
- **Voice Commands**: Add events naturally using voice input
- **Smart Reminders**: AI-powered contextual reminders
- **Multi-Event Extraction**: Capture multiple events from a single image
- **Real-time Updates**: Live calendar synchronization
- **Responsive Design**: Works seamlessly on mobile, tablet, and desktop

## Tech Stack

### Backend (Python)
- **FastAPI**: High-performance async Python web framework
- **SQLAlchemy 2.0**: Async ORM with Alembic migrations
- **Gemini 2.0 Flash**: Primary AI vision and text generation
- **OpenAI GPT-4**: Fallback AI provider
- **SQLite**: Development database (PostgreSQL-ready for production)
- **Poetry**: Dependency management

### Frontend (React)
- **React + TypeScript**: Modern UI framework
- **react-big-calendar**: Calendar component
- **moment.js**: Date/time handling
- **Axios**: HTTP client

## Project Structure

```
couplecal/
├── backend/
│   ├── calendar-service/     # Event management API
│   ├── image-service/         # AI vision for image processing
│   └── ai-agent-service/      # AI text generation & voice
├── frontend/
│   └── couplecal-ui/         # React TypeScript UI
└── docs/                      # Complete architecture docs
```

## Quick Start

### Prerequisites

- Python 3.11+
- Node.js 18+
- Poetry (`pip install poetry`)

### Backend Setup

```bash
# Calendar Service
cd backend/calendar-service
poetry install
cp .env.example .env  # Add your config
poetry run alembic upgrade head
poetry run uvicorn app.main:app --reload --port 8000

# Image Service
cd backend/image-service
poetry install
cp .env.example .env  # Add Gemini/OpenAI API keys
poetry run uvicorn app.main:app --reload --port 8001

# AI Agent Service
cd backend/ai-agent-service
poetry install
cp .env.example .env
poetry run uvicorn app.main:app --reload --port 8002
```

### Frontend Setup

```bash
cd frontend/couplecal-ui
npm install
npm start  # Runs on http://localhost:3000
```

## Environment Variables

### Calendar Service (.env)
```
DATABASE_URL=sqlite:///./couplecal.db
SECRET_KEY=your-secret-key
```

### Image Service (.env)
```
GEMINI_API_KEY=your-gemini-api-key
OPENAI_API_KEY=your-openai-api-key  # Fallback
```

### AI Agent Service (.env)
```
EURI_API_KEY=your-euri-key
DEEPSEEK_API_KEY=your-deepseek-key
GEMINI_API_KEY=your-gemini-key
OPENAI_API_KEY=your-openai-key
```

## Documentation

Complete architecture and technical documentation is available in the [docs/](./docs) folder:

- **Architecture Overview**: System design and microservices
- **AI Agent Architecture**: Multi-model AI orchestration
- **Data Models**: Database schema and relationships
- **User Flows**: Sequence diagrams and interactions
- **Deployment**: AWS infrastructure setup
- **Technology Stack**: Complete Python/React stack details

## API Endpoints

### Calendar Service (Port 8000)
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login and get JWT token
- `GET /events` - List all events
- `POST /events` - Create new event
- `DELETE /events/{id}` - Delete event

### Image Service (Port 8001)
- `POST /extract-calendar` - Extract events from image

### AI Agent Service (Port 8002)
- `POST /process` - Process voice/text input to create event

## Development

### Run Tests
```bash
cd backend/calendar-service
poetry run pytest
```

### Code Quality
```bash
poetry run black .      # Format
poetry run ruff check .  # Lint
poetry run mypy app/    # Type check
```

## License

MIT

## Contributing

Contributions are welcome! Please read the documentation in `/docs` before submitting PRs.
