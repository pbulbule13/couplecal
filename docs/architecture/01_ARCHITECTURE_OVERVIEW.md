# CoupleCal: System Architecture Overview (Python Stack)

## Executive Summary

CoupleCal is an AI-first, production-grade scheduling and task management system designed for busy couples with children. The architecture emphasizes **intelligent automation, voice-first interaction, and zero-failure operation** through a multi-agent AI approach, **built entirely on Python and its ecosystem**.

## Architecture Philosophy

### Core Principles
1. **AI-First Design**: Every feature is powered by intelligent agents using Python's rich AI/ML ecosystem
2. **Zero-Failure Tolerance**: Mission-critical system with multi-level fallbacks
3. **Voice-Native**: Designed for hands-free operation while driving or multitasking
4. **Minimal Cognitive Load**: Simple UI, maximum intelligence
5. **Scalable & Extensible**: Microservices-based for independent scaling
6. **Python-Native**: Leverages Python's strengths in AI/ML, async I/O, and rapid development

### Key Differentiators
- **Image-to-Calendar AI**: Proprietary OCR + LLM pipeline using Python vision libraries
- **Multi-Agent Orchestration**: Specialized AI agents using LangChain and Python frameworks
- **Context-Aware Reminders**: LLM-generated, role-specific, actionable notifications
- **Full Voice Mode**: Complete hands-free operation using Python audio processing

---

## System Architecture

### High-Level Architecture

```mermaid
graph TB
    subgraph "Client Layer"
        WEB[Web UI - React/Next.js or Django Templates]
        VOICE[Voice Interface]
        MOBILE[Mobile App - Future]
    end

    subgraph "API Gateway Layer"
        APIGW[API Gateway - FastAPI Gateway]
        WS[WebSocket Server - FastAPI]
    end

    subgraph "Core Services Layer - Python FastAPI"
        CS[Calendar Service - FastAPI]
        TS[Task Service - FastAPI]
        NS[Notification Service - FastAPI]
        VS[Voice Service - FastAPI]
        IPS[Image Processing - FastAPI]
        US[User Service - FastAPI]
    end

    subgraph "AI/LLM Orchestration Layer - Python"
        AIO[AI Orchestrator - LangChain]

        subgraph "Specialized Agents - Python"
            OCR_AGENT[Image-to-Calendar Agent<br/>OpenCV + Tesseract + GPT-4V]
            VOICE_AGENT[Voice Command Agent<br/>Whisper + LangChain]
            REMINDER_AGENT[Smart Reminder Agent<br/>LangChain + Custom Prompts]
            SUMMARY_AGENT[Daily Summary Agent<br/>LangChain]
            TASK_AGENT[Task Intelligence Agent<br/>LangChain]
        end

        subgraph "LLM Providers with Fallback"
            LLM1[Primary: OpenAI GPT-4<br/>Python SDK]
            LLM2[Fallback 1: Anthropic Claude<br/>Python SDK]
            LLM3[Fallback 2: Google Gemini<br/>Python SDK]
            LLM4[Fallback 3: Local LLM<br/>PyTorch + Transformers]
        end
    end

    subgraph "Integration Layer"
        GCAL[Google Calendar API<br/>google-api-python-client]
        ALEXA[Alexa Skills<br/>ask-sdk-python]
        GHOME[Google Home Actions<br/>google-assistant-sdk]
        SMS[SMS/Push - Twilio Python SDK]
    end

    subgraph "Data Layer"
        POSTGRES[(PostgreSQL - Primary<br/>SQLAlchemy ORM)]
        REDIS[(Redis - Cache/Queue<br/>redis-py)]
        S3[(Object Storage - Images<br/>boto3)]
        VECTOR[(Vector DB - Embeddings<br/>Pinecone/ChromaDB)]
    end

    WEB --> APIGW
    VOICE --> APIGW
    APIGW --> CS
    APIGW --> TS
    APIGW --> NS
    APIGW --> VS
    APIGW --> IPS
    APIGW --> US
    WS --> NS

    CS --> AIO
    TS --> AIO
    NS --> AIO
    VS --> AIO
    IPS --> AIO

    AIO --> OCR_AGENT
    AIO --> VOICE_AGENT
    AIO --> REMINDER_AGENT
    AIO --> SUMMARY_AGENT
    AIO --> TASK_AGENT

    OCR_AGENT --> LLM1
    VOICE_AGENT --> LLM1
    REMINDER_AGENT --> LLM1
    SUMMARY_AGENT --> LLM1
    TASK_AGENT --> LLM1

    LLM1 -.Fallback.-> LLM2
    LLM2 -.Fallback.-> LLM3
    LLM3 -.Fallback.-> LLM4

    CS --> POSTGRES
    TS --> POSTGRES
    US --> POSTGRES
    NS --> REDIS
    IPS --> S3

    CS --> GCAL
    NS --> ALEXA
    NS --> GHOME
    NS --> SMS

    OCR_AGENT --> VECTOR
    VOICE_AGENT --> VECTOR
```

---

## Architectural Layers

### 1. Client Layer
**Purpose**: User interaction interfaces

**Components**:
- **Web UI**: React/Next.js (for rich SPA) OR Django templates + HTMX (for simpler approach)
- **Voice Interface**: Full voice mode with Python backend processing
- **Mobile App**: Future enhancement using React Native or Flutter

**Design Decisions**:
- **Option A (Modern SPA)**: Next.js for SER + FastAPI backend (decoupled)
- **Option B (Monolithic)**: Django templates + HTMX (simpler, faster development)
- **Chosen**: Next.js + FastAPI for flexibility and modern UX

### 2. API Gateway Layer
**Purpose**: Single entry point, authentication, rate limiting, request routing

**Technology**: **FastAPI** (Python async framework)

**Components**:
- **API Gateway**: FastAPI with middleware for auth, CORS, rate limiting
- **WebSocket Server**: FastAPI WebSocket support for real-time notifications
- **Auth Service**: JWT-based authentication using `python-jose` and `passlib`

**Design Decisions**:
- FastAPI chosen for: async/await support, automatic OpenAPI docs, Pydantic validation, high performance
- Alternative considered: Django REST Framework (more batteries-included but slower)

### 3. Core Services Layer
**Purpose**: Business logic microservices

**Technology**: **FastAPI** for all microservices

**Services**:
1. **Calendar Service**: Event management, consolidation, conflict detection
2. **Task Service**: Chore tracking, carry-forward logic, completion tracking
3. **Notification Service**: Reminder scheduling, delivery orchestration
4. **Voice Service**: Voice command processing, TTS generation
5. **Image Processing Service**: Photo upload, OCR preprocessing, event extraction
6. **User Service**: User management, family profiles, role assignments

**Python Stack per Service**:
```python
# Common dependencies for each service
fastapi>=0.109.0
uvicorn[standard]>=0.27.0
sqlalchemy>=2.0.25
alembic>=1.13.1
pydantic>=2.6.0
redis>=5.0.1
python-jose[cryptography]>=3.3.0
passlib[bcrypt]>=1.7.4
```

**Design Decisions**:
- **FastAPI** over Flask: Async support, automatic validation, OpenAPI docs
- **FastAPI** over Django: Microservices-friendly, lighter weight, faster
- Each service runs as independent Python process with uvicorn

### 4. AI/LLM Orchestration Layer
**Purpose**: Intelligent processing with zero-failure guarantee

**Architecture Pattern**: Multi-Agent System with Hierarchical Fallback

**Technology Stack**:
- **LangChain**: Agent orchestration, prompt management, LLM abstraction
- **OpenAI Python SDK**: Primary LLM integration
- **Anthropic Python SDK**: Fallback LLM
- **Google Generative AI**: Fallback LLM
- **PyTorch + Transformers**: Local LLM fallback
- **LangSmith**: LLM observability and debugging

**Components**:
- **AI Orchestrator**: LangChain-based routing to specialized agents
- **Specialized Agents**: Domain-specific AI agents using LangChain
- **LLM Provider Pool**: Multiple LLM providers with automatic failover

**Python Implementation**:
```python
# ai_orchestrator.py
from langchain.chat_models import ChatOpenAI, ChatAnthropic
from langchain.agents import AgentExecutor, create_openai_functions_agent
from langchain.callbacks import CircuitBreakerCallback

class AIOrchestrator:
    def __init__(self):
        self.primary_llm = ChatOpenAI(model="gpt-4-turbo")
        self.fallback1_llm = ChatAnthropic(model="claude-3-5-sonnet-20241022")
        self.fallback2_llm = ChatGoogleGenerativeAI(model="gemini-pro")
        self.local_llm = LlamaCppLLM(model_path="./models/llama-3.1-70b")

    async def generate(self, prompt: str, agent_type: str):
        """Generate with multi-tier fallback"""
        llms = [self.primary_llm, self.fallback1_llm,
                self.fallback2_llm, self.local_llm]

        for llm in llms:
            try:
                result = await llm.agenerate([prompt])
                return result
            except Exception as e:
                logger.error(f"LLM {llm} failed: {e}")
                continue

        raise AllProvidersFailedError()
```

**Design Decisions**:
- **LangChain** chosen for: Agent abstraction, prompt templates, LLM chaining, callbacks
- Python native for AI/ML: Rich ecosystem (PyTorch, Transformers, OpenCV, scikit-learn)
- Async/await throughout for concurrent LLM calls

### 5. Integration Layer
**Purpose**: External service integrations

**Python SDKs**:
- **Google Calendar**: `google-api-python-client`, `google-auth`
- **Alexa Skills**: `ask-sdk-python`
- **Google Home**: `google-assistant-sdk`
- **SMS/Push**: `twilio`, `pyfcm`

**Design Decisions**:
- Use official Python SDKs for all integrations
- Async wrappers where needed (e.g., `aiogoogle`)
- Adapter pattern for integration abstraction

### 6. Data Layer
**Purpose**: Persistent and temporary data storage

**Technology Stack**:
- **PostgreSQL**: Primary database with **SQLAlchemy 2.0** ORM
- **Redis**: Caching, sessions, queues with **redis-py** and **aioredis**
- **Alembic**: Database migrations
- **boto3**: S3 object storage (Python AWS SDK)
- **Pinecone/ChromaDB**: Vector database for embeddings

**SQLAlchemy Models Example**:
```python
# models/event.py
from sqlalchemy import Column, String, DateTime, ForeignKey, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid

class Event(Base):
    __tablename__ = "events"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    family_id = Column(UUID(as_uuid=True), ForeignKey("families.id"), nullable=False)
    created_by = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    title = Column(String(500), nullable=False)
    description = Column(String)
    start_time = Column(DateTime(timezone=True), nullable=False)
    end_time = Column(DateTime(timezone=True), nullable=False)
    event_type = Column(String(50), nullable=False)
    source = Column(String(50), nullable=False)
    metadata = Column(JSON, default=dict)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)
    updated_at = Column(DateTime(timezone=True), onupdate=datetime.utcnow)

    # Relationships
    family = relationship("Family", back_populates="events")
    creator = relationship("User", back_populates="created_events")
    attendees = relationship("EventAttendee", back_populates="event")
    reminders = relationship("Reminder", back_populates="event")
```

**Alembic Migration**:
```python
# alembic/versions/001_create_events_table.py
def upgrade():
    op.create_table(
        'events',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('family_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('title', sa.String(500), nullable=False),
        sa.Column('start_time', sa.DateTime(timezone=True), nullable=False),
        sa.Column('end_time', sa.DateTime(timezone=True), nullable=False),
        # ... more columns
    )
    op.create_index('idx_events_family_start', 'events', ['family_id', 'start_time'])
```

**Design Decisions**:
- **SQLAlchemy 2.0**: Modern async support, type hints, improved API
- **Alembic**: Industry-standard migrations, version control for schema
- **Async drivers**: `asyncpg` for PostgreSQL, `aioredis` for Redis

---

## Key Architectural Patterns

### 1. Event-Driven Architecture
- Services communicate via events (Celery + Redis/RabbitMQ)
- Asynchronous processing for long-running tasks
- Event sourcing for audit trail

### 2. CQRS (Command Query Responsibility Segregation)
- Separate read and write models for calendar data
- Optimized read models for UI performance
- Write models for complex business logic

### 3. Circuit Breaker Pattern
- Automatic fallback for LLM failures using LangChain callbacks
- Health checks for all external dependencies
- Graceful degradation

### 4. Saga Pattern
- Distributed transactions for multi-service operations
- Compensating transactions for rollback
- Example: Voice command → Calendar event + Notification + Task

### 5. API Gateway Pattern (FastAPI)
- Single entry point for all client requests
- Cross-cutting concerns (auth, logging, rate limiting) as middleware
- Service discovery and routing

---

## Python Technology Stack Summary

| Layer | Technology | Why Python/This Library |
|-------|------------|------------------------|
| **API Framework** | FastAPI | Async/await, automatic docs, Pydantic validation, fastest Python framework |
| **ORM** | SQLAlchemy 2.0 | Async support, mature, industry standard, type hints |
| **Migrations** | Alembic | Integrated with SQLAlchemy, version control for DB |
| **AI/ML** | LangChain | Agent orchestration, LLM abstraction, prompt management |
| **LLM SDKs** | openai, anthropic, google-generativeai | Official Python SDKs |
| **Computer Vision** | OpenCV, Pillow | Image preprocessing for OCR |
| **OCR** | pytesseract | Python wrapper for Tesseract |
| **Audio** | whisper (OpenAI Python), pydub | Speech processing |
| **Task Queue** | Celery | Distributed task queue, async workers |
| **Message Broker** | Redis / RabbitMQ | Celery backend, pub/sub |
| **Caching** | redis-py, aioredis | Sync and async Redis clients |
| **Validation** | Pydantic | Data validation, settings management |
| **Auth** | python-jose, passlib | JWT, password hashing |
| **HTTP Client** | httpx | Async HTTP client |
| **Testing** | pytest, pytest-asyncio | Unit and integration testing |
| **Type Checking** | mypy | Static type checking |
| **Code Quality** | black, ruff, pylint | Formatting and linting |
| **Dependency Management** | Poetry | Modern dependency management |

---

## Scalability Strategy

### Horizontal Scaling (Python-Specific)
- **Stateless FastAPI services**: Easy horizontal scaling behind load balancer
- **Gunicorn/Uvicorn workers**: Multiple worker processes per container
- **Celery workers**: Scale background job processing independently
- **Auto-scaling**: Based on metrics (CPU, memory, request rate)

### Vertical Scaling
- **AI Orchestrator**: Python services with GPU support for local LLM
- **Database**: Read replicas for query performance
- **Caching**: Redis cluster to reduce database load

### Python Performance Optimizations
- **Async/await**: FastAPI's async support for I/O-bound operations
- **uvloop**: Faster event loop (2-4x faster than default)
- **orjson**: Faster JSON serialization (2-3x faster than standard json)
- **Cython**: Compile performance-critical paths to C
- **PyPy**: Alternative Python runtime (not compatible with all libraries)

---

## Security Architecture

### Authentication & Authorization (Python)
- **JWT tokens**: `python-jose` for token generation/verification
- **Password hashing**: `passlib` with bcrypt
- **OAuth 2.0**: `authlib` for third-party integrations
- **Role-based access control**: FastAPI dependencies for authorization

**Example**:
```python
# auth.py
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

async def get_current_user(token: str = Depends(oauth2_scheme)) -> User:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    user = await get_user_by_id(user_id)
    if user is None:
        raise credentials_exception
    return user
```

### Data Security (Python)
- **Encryption at rest**: PostgreSQL pgcrypto, boto3 S3 encryption
- **Encryption in transit**: TLS 1.3 (uvicorn with SSL)
- **PII data masking**: Custom logging filters
- **Secrets management**: `python-dotenv`, AWS Secrets Manager

---

## Monitoring & Observability (Python)

### Logging
- **structlog**: Structured logging for better parsing
- **loguru**: Alternative: simpler, more Pythonic logging
- **Centralized**: ELK stack or CloudWatch
- **Correlation IDs**: FastAPI middleware for request tracking

### Metrics
- **Prometheus**: `prometheus-fastapi-instrumentator` for metrics
- **Custom metrics**: `prometheus_client` library
- **Business metrics**: Events created, voice commands processed

### Tracing
- **OpenTelemetry**: `opentelemetry-python` for distributed tracing
- **Jaeger/Zipkin**: Trace visualization
- **LangSmith**: LLM-specific tracing and debugging

**Example**:
```python
# monitoring.py
from prometheus_fastapi_instrumentator import Instrumentator
from opentelemetry import trace
from opentelemetry.exporter.jaeger import JaegerExporter
from opentelemetry.sdk.trace import TracerProvider

# Prometheus metrics
instrumentator = Instrumentator()
instrumentator.instrument(app).expose(app)

# OpenTelemetry tracing
tracer_provider = TracerProvider()
tracer_provider.add_span_processor(
    BatchSpanProcessor(JaegerExporter())
)
trace.set_tracer_provider(tracer_provider)
```

---

## Disaster Recovery & Business Continuity

### Backup Strategy (Python)
- **Automated daily database backups**: Custom Python scripts or managed RDS
- **S3 lifecycle policies**: boto3 for archival
- **Redis persistence**: RDB + AOF snapshots

### Python-Specific Considerations
- **Package pinning**: Poetry lock file for reproducible builds
- **Virtual environments**: Isolated dependencies per service
- **Containerization**: Docker for consistent deployments

---

## Future Enhancements

### Phase 2 (6-12 months)
- **Async optimization**: Full async/await throughout codebase
- **Cython compilation**: Speed up critical paths
- **ML model fine-tuning**: Custom models for calendar extraction
- **gRPC**: Replace REST with gRPC for inter-service communication

### Phase 3 (12-24 months)
- **Predictive scheduling**: scikit-learn/PyTorch for ML recommendations
- **Real-time collaboration**: Python WebSockets for multi-user editing
- **Advanced analytics**: pandas, numpy for family insights
- **Custom ML models**: Fine-tuned transformers for domain-specific tasks

---

## Python Development Workflow

### Package Management
```toml
# pyproject.toml
[tool.poetry]
name = "couplecal-api"
version = "1.0.0"
description = "AI-first family scheduling platform"
authors = ["CoupleCal Team"]

[tool.poetry.dependencies]
python = "^3.11"
fastapi = "^0.109.0"
uvicorn = {extras = ["standard"], version = "^0.27.0"}
sqlalchemy = "^2.0.25"
alembic = "^1.13.1"
pydantic = "^2.6.0"
redis = "^5.0.1"
celery = "^5.3.6"
langchain = "^0.1.4"
openai = "^1.10.0"
anthropic = "^0.18.0"
opencv-python = "^4.9.0"
pytesseract = "^0.3.10"
python-jose = {extras = ["cryptography"], version = "^3.3.0"}
passlib = {extras = ["bcrypt"], version = "^1.7.4"}
httpx = "^0.26.0"

[tool.poetry.dev-dependencies]
pytest = "^7.4.4"
pytest-asyncio = "^0.23.3"
black = "^23.12.1"
ruff = "^0.1.13"
mypy = "^1.8.0"

[build-system]
requires = ["poetry-core>=1.0.0"]
build-backend = "poetry.core.masonry.api"
```

### Code Quality Tools
- **black**: Code formatting (PEP 8)
- **ruff**: Fast linter (replaces flake8, isort, etc.)
- **mypy**: Static type checking
- **pytest**: Testing framework

---

## Conclusion

This Python-native architecture provides a **production-grade, scalable, AI-first system** that prioritizes:

1. **Zero-failure operation** through multi-level fallbacks using Python's rich AI/ML ecosystem
2. **Voice-first interaction** with Python audio processing libraries
3. **Intelligent automation** via LangChain and specialized AI agents
4. **Elegant user experience** with FastAPI's automatic API documentation
5. **Rapid development** with Python's extensive libraries and frameworks

The microservices architecture using **FastAPI** enables independent scaling and deployment, while **LangChain** and Python's AI/ML libraries ensure intelligent, context-aware functionality. The system is designed to grow with the family's needs while maintaining high availability and performance.

**Python Advantages for CoupleCal**:
- ✅ Best ecosystem for AI/ML (LangChain, PyTorch, Transformers)
- ✅ Rapid development and prototyping
- ✅ Extensive libraries for image/audio processing
- ✅ Async/await support in FastAPI for high performance
- ✅ Easy integration with all LLM providers (official SDKs)
- ✅ Strong typing with Pydantic for data validation
- ✅ Excellent testing frameworks (pytest)
