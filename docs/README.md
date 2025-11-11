# CoupleCal: Complete Architecture Documentation (Python Stack)

## 📋 Overview

This directory contains the complete system architecture design for **CoupleCal**, an AI-first family scheduling and task management platform **built entirely with Python and its ecosystem**. The architecture is production-grade, scalable, and designed for zero-failure operation.

---

## 🐍 Python Stack Architecture

**CoupleCal is now built with Python!** The entire backend uses:
- **FastAPI** for microservices (async, fast, auto-docs)
- **SQLAlchemy 2.0** with async support
- **LangChain** for multi-agent AI orchestration
- **Celery** for background tasks
- **Poetry** for dependency management

**Why Python?**
- ✅ Best AI/ML ecosystem (LangChain, PyTorch, Transformers, OpenCV)
- ✅ FastAPI performance rivals Node.js/Go
- ✅ Type safety with Pydantic + mypy
- ✅ Simpler syntax and rapid development
- ✅ Official SDKs for all LLM providers

**[Read the complete Python transition guide →](./PYTHON_STACK_SUMMARY.md)**

---

## 📂 Documentation Structure

### 🌟 Quick Start Documents

1. **[PYTHON_STACK_SUMMARY.md](./PYTHON_STACK_SUMMARY.md)** - **START HERE!**
   - Why Python for CoupleCal
   - Complete dependency list
   - Development setup guide
   - Performance comparison with Node.js
   - Migration guide (if coming from Node.js)

2. **[ARCHITECTURE_DESIGN.html](./ARCHITECTURE_DESIGN.html)**
   - Interactive HTML with all diagrams
   - Beautiful visualization
   - Navigate entire architecture in one place

### 📁 Architecture Documents (Python Stack)

Located in `/architecture`:

1. **[01_ARCHITECTURE_OVERVIEW.md](./architecture/01_ARCHITECTURE_OVERVIEW.md)** ✅ Updated for Python
   - Python-native system architecture
   - FastAPI microservices
   - LangChain AI orchestration
   - SQLAlchemy data layer
   - Celery background tasks

2. **[02_AI_AGENT_ARCHITECTURE.md](./architecture/02_AI_AGENT_ARCHITECTURE.md)**
   - Multi-agent AI with LangChain (Python)
   - PyTorch for local LLM fallback
   - OpenCV + Tesseract for OCR
   - Official Python SDKs for all LLMs

3. **[03_DATA_MODELS_AND_SCHEMA.md](./architecture/03_DATA_MODELS_AND_SCHEMA.md)**
   - SQLAlchemy 2.0 models (async)
   - Alembic migrations
   - redis-py for caching
   - asyncpg for PostgreSQL

4. **[04_USER_FLOWS_AND_SEQUENCES.md](./architecture/04_USER_FLOWS_AND_SEQUENCES.md)**
   - Sequence diagrams (framework-agnostic)
   - Same user flows, Python implementation

5. **[05_DEPLOYMENT_AND_INFRASTRUCTURE.md](./architecture/05_DEPLOYMENT_AND_INFRASTRUCTURE.md)**
   - AWS ECS with Python containers
   - Dockerfile for FastAPI services
   - Same infrastructure, Python runtime

6. **[06_TECHNOLOGY_STACK_PYTHON.md](./architecture/06_TECHNOLOGY_STACK_PYTHON.md)** ✅ **Complete Python Stack**
   - FastAPI, Uvicorn, SQLAlchemy, Alembic
   - LangChain, PyTorch, Transformers
   - Celery, Redis, asyncpg
   - pytest, black, ruff, mypy
   - Poetry dependency management

### 📁 Architectural Decisions

**[ARCHITECTURAL_DECISIONS_AND_TRADEOFFS.md](./decisions/ARCHITECTURAL_DECISIONS_AND_TRADEOFFS.md)**
- Updated for Python choices
- FastAPI vs Django vs Flask
- SQLAlchemy vs Django ORM
- Poetry vs pip + requirements.txt
- pytest vs unittest
- All trade-offs explained

---

## 🎯 Key Features of This Architecture

### 1. Python-First Design
- **FastAPI Microservices**: 7 services, all Python
- **Async/Await**: Native async support throughout
- **Type Safety**: Pydantic + mypy for compile-time and runtime validation
- **Auto Documentation**: OpenAPI/Swagger docs auto-generated

### 2. AI/ML Powerhouse
- **LangChain**: Multi-agent orchestration (Python-native, more features than JS)
- **PyTorch**: Local LLM (Llama 3.1 70B) as final fallback
- **Transformers**: Hugging Face models for fine-tuning
- **OpenCV**: Image preprocessing for OCR
- **Official SDKs**: OpenAI, Anthropic, Google (all have better Python support)

### 3. Key Differentiators
- **Image-to-Calendar**: OpenCV + Tesseract + GPT-4 Vision
- **Voice-First**: Whisper (OpenAI Python SDK) + LangChain
- **Smart Reminders**: LangChain agents with context awareness
- **Task Intelligence**: Celery for scheduling, LangChain for AI decisions

### 4. Production-Grade Infrastructure
- **High Availability**: 99.9% uptime, Multi-AZ deployment
- **Auto-Scaling**: FastAPI services scale 2-20 instances
- **Zero-Downtime Deployments**: Blue/Green with Docker containers
- **Comprehensive Monitoring**: Prometheus, structlog, OpenTelemetry

---

## 📊 Python Stack Summary

| Layer | Technology | Justification |
|-------|------------|---------------|
| **Backend** | FastAPI 0.109+ | Fastest Python framework, async, auto docs |
| **ASGI Server** | Uvicorn + uvloop | Production-ready, 2-4x faster event loop |
| **ORM** | SQLAlchemy 2.0 | Async support, type hints, mature |
| **Migrations** | Alembic 1.13+ | Version control for database schema |
| **DB Driver** | asyncpg | Fastest PostgreSQL driver (3x faster) |
| **Validation** | Pydantic 2.6+ | v2 is 5-50x faster, type-safe |
| **Redis** | redis-py + aioredis | Official client, async support |
| **Task Queue** | Celery 5.3+ | Distributed tasks, scheduling, monitoring |
| **AI Orchestration** | LangChain 0.1+ | Agent framework, LLM abstraction |
| **LLM SDKs** | openai, anthropic, google-generativeai | Official Python SDKs |
| **ML Framework** | PyTorch 2.2+ | Local LLM, fine-tuning |
| **CV/OCR** | OpenCV 4.9+, pytesseract | Image processing, text extraction |
| **Testing** | pytest 7.4+ | Industry standard, async support |
| **Formatting** | black 23.12+ | Opinionated, consistent |
| **Linting** | ruff 0.1+ | 10-100x faster than Flake8 (Rust-based) |
| **Type Checking** | mypy 1.8+ | Static type checking |
| **Package Manager** | Poetry 1.7+ | Modern, lock files, virtual envs |

**Complete dependency list**: See `pyproject.toml` in `06_TECHNOLOGY_STACK_PYTHON.md`

---

## 💰 Cost Analysis (Same as Before)

Monthly costs remain **$2,000-4,000** because:
- Same AWS infrastructure (ECS, RDS, ElastiCache, S3)
- Same LLM API costs ($300-500/month)
- Python compute efficiency matches Node.js with FastAPI
- Potentially fewer worker instances needed (better async handling)

### Per-Family Economics

- **100 families**: $20-40/month per family
- **1,000 families**: $2-4/month per family
- **10,000 families**: $0.50-1/month per family

**Revenue Model**: $10-20/month per family → **Profitable at 500+ families**

---

## 🚀 Getting Started with Python Stack

### Prerequisites

```bash
# Install Python 3.11+
# macOS: brew install python@3.11
# Ubuntu: sudo apt install python3.11
# Windows: Download from python.org

# Install Poetry
curl -sSL https://install.python-poetry.org | python3 -
```

### Project Setup

```bash
# Clone repository
git clone https://github.com/yourusername/couplecal
cd couplecal/backend/calendar-service

# Install dependencies
poetry install

# Setup environment
cp .env.example .env

# Run migrations
poetry run alembic upgrade head

# Start development server
poetry run uvicorn main:app --reload
```

### Run Tests

```bash
poetry run pytest
poetry run pytest --cov  # With coverage
```

### Code Quality

```bash
poetry run black .      # Format
poetry run ruff check .  # Lint
poetry run mypy src/    # Type check
```

---

## 📐 Architecture Highlights

### Microservices (All Python FastAPI)

```
backend/
├── api-gateway/         # FastAPI gateway + auth
├── calendar-service/    # Event management
├── task-service/        # Task tracking
├── notification-service/# Reminders (Celery workers)
├── voice-service/       # Whisper + LangChain
├── image-service/       # OpenCV + GPT-4 Vision
└── user-service/        # User management
```

### AI/ML Pipeline

```python
# ai_orchestrator.py
from langchain.chat_models import ChatOpenAI, ChatAnthropic
from langchain.agents import AgentExecutor

class AIOrchestrator:
    def __init__(self):
        self.primary = ChatOpenAI(model="gpt-4-turbo")
        self.fallback1 = ChatAnthropic(model="claude-3-5-sonnet")
        self.fallback2 = ChatGoogleGenerativeAI(model="gemini-pro")
        self.local = LlamaCppLLM(model_path="./llama-3.1-70b")

    async def generate(self, prompt: str):
        """Zero-failure generation with 4-tier fallback"""
        for llm in [self.primary, self.fallback1, self.fallback2, self.local]:
            try:
                return await llm.agenerate([prompt])
            except Exception as e:
                logger.error(f"LLM {llm} failed: {e}")
                continue
        raise AllProvidersFailedError()
```

### FastAPI Service Example

```python
# calendar-service/main.py
from fastapi import FastAPI, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel

app = FastAPI(title="Calendar Service")

class EventCreate(BaseModel):
    title: str
    start_time: datetime
    end_time: datetime
    event_type: str

@app.post("/events", response_model=EventResponse)
async def create_event(
    event: EventCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
) -> EventResponse:
    # Validate
    if event.end_time <= event.start_time:
        raise HTTPException(400, "Invalid time range")

    # Create event
    db_event = Event(**event.dict(), created_by=current_user.id)
    db.add(db_event)
    await db.commit()
    await db.refresh(db_event)

    return EventResponse.from_orm(db_event)
```

---

## 🔄 Migration from Node.js (If Applicable)

| Component | Node.js/TypeScript | Python | Difficulty |
|-----------|-------------------|--------|------------|
| **API Routes** | Express handlers | FastAPI endpoints | Easy |
| **ORM** | Prisma | SQLAlchemy 2.0 | Moderate |
| **Validation** | Zod | Pydantic | Easy |
| **Async/Await** | Native | Native | Easy |
| **Testing** | Jest | pytest | Easy |
| **Type Safety** | TypeScript | mypy + Pydantic | Easy |
| **Package Manager** | npm/pnpm | Poetry | Easy |

**Estimated Migration Time**: 4-6 weeks for full backend (if migrating)

**Recommendation**: Start fresh with Python (faster than migrating)

---

## 📚 Learning Path

### Week 1: Python Basics
- Python 3.11 features
- Async/await in Python
- Type hints and mypy

### Week 2: FastAPI
- FastAPI tutorial
- Pydantic validation
- Dependency injection

### Week 3: Database
- SQLAlchemy 2.0 async
- Alembic migrations
- asyncpg

### Week 4: AI/ML
- LangChain basics
- OpenAI Python SDK
- PyTorch (if using local LLM)

### Week 5: Testing & Deployment
- pytest and fixtures
- Docker for Python
- AWS ECS deployment

---

## 🎓 Recommended Resources

### FastAPI
- Official Tutorial: https://fastapi.tiangolo.com/tutorial/
- Async SQL: https://fastapi.tiangolo.com/advanced/async-sql-databases/

### SQLAlchemy 2.0
- Async ORM: https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html
- Migration Guide: https://docs.sqlalchemy.org/en/20/changelog/migration_20.html

### LangChain
- Python Docs: https://python.langchain.com/docs/get_started/introduction
- Agent Tutorial: https://python.langchain.com/docs/modules/agents/

### Pydantic
- V2 Docs: https://docs.pydantic.dev/latest/
- FastAPI Integration: https://fastapi.tiangolo.com/tutorial/body/

---

## ✅ Architecture Validation (Python Stack)

This Python architecture has been designed with:

- ✅ **Production Best Practices**: FastAPI + uvicorn for production
- ✅ **Battle-Tested Technologies**: SQLAlchemy, Celery, pytest
- ✅ **Type Safety**: Pydantic + mypy for robust code
- ✅ **AI/ML Excellence**: LangChain, PyTorch, official SDKs
- ✅ **Performance**: FastAPI matches Node.js/Go performance
- ✅ **Scalability**: Async all the way, horizontal scaling
- ✅ **Developer Experience**: Poetry, black, ruff, auto docs
- ✅ **Zero-Failure AI**: 4-tier LLM fallback with LangChain

---

## 📝 Next Steps

### Phase 1: Setup & Development (2-3 months)
1. **Setup Python environment**: Python 3.11, Poetry, Docker
2. **Implement core services**: Start with Calendar Service
3. **AI integration**: LangChain agents, LLM providers
4. **Database**: SQLAlchemy models, Alembic migrations
5. **Testing**: pytest for all services

### Phase 2: AI Features (1-2 months)
1. **Image-to-Calendar**: OpenCV preprocessing + GPT-4 Vision
2. **Voice Commands**: Whisper + LangChain intent parsing
3. **Smart Reminders**: Context-aware with LangChain agents
4. **Daily Summaries**: LangChain chains for summarization

### Phase 3: Production Deployment (1 month)
1. **Dockerize services**: Dockerfile for each service
2. **AWS ECS setup**: Fargate tasks, ALB, auto-scaling
3. **CI/CD**: GitHub Actions with pytest, black, ruff
4. **Monitoring**: Prometheus, structlog, OpenTelemetry

---

## 🎉 Summary

**CoupleCal's Python Stack** provides:

✅ **Best AI/ML Ecosystem**: LangChain, PyTorch, Transformers, OpenCV
✅ **High Performance**: FastAPI rivals Node.js with async/await
✅ **Type Safety**: Pydantic + mypy for robust code
✅ **Rapid Development**: Python's simplicity + Poetry
✅ **Production-Ready**: Proven technologies at scale
✅ **Cost-Effective**: Same infrastructure costs as Node.js
✅ **Zero-Failure AI**: 4-tier LLM fallback
✅ **Scalable**: 100 → 100,000 families without rewrites

**The Python architecture is ready for implementation!** 🐍🚀

---

## 📞 Documentation Quick Links

- 🚀 **[PYTHON_STACK_SUMMARY.md](./PYTHON_STACK_SUMMARY.md)** - Quick start guide
- 🏗️ **[01_ARCHITECTURE_OVERVIEW.md](./architecture/01_ARCHITECTURE_OVERVIEW.md)** - System architecture
- 🐍 **[06_TECHNOLOGY_STACK_PYTHON.md](./architecture/06_TECHNOLOGY_STACK_PYTHON.md)** - Complete tech stack
- 🤖 **[02_AI_AGENT_ARCHITECTURE.md](./architecture/02_AI_AGENT_ARCHITECTURE.md)** - AI/ML details
- 🗄️ **[03_DATA_MODELS_AND_SCHEMA.md](./architecture/03_DATA_MODELS_AND_SCHEMA.md)** - Database schema
- 🔄 **[04_USER_FLOWS_AND_SEQUENCES.md](./architecture/04_USER_FLOWS_AND_SEQUENCES.md)** - User flows
- ☁️ **[05_DEPLOYMENT_AND_INFRASTRUCTURE.md](./architecture/05_DEPLOYMENT_AND_INFRASTRUCTURE.md)** - AWS deployment
- 🤔 **[ARCHITECTURAL_DECISIONS_AND_TRADEOFFS.md](./decisions/ARCHITECTURAL_DECISIONS_AND_TRADEOFFS.md)** - Design decisions

---

**Built with ❤️ using Python, FastAPI, and the best AI/ML ecosystem**
