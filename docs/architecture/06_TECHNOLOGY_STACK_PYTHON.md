# CoupleCal: Complete Python Technology Stack

## Overview

This document provides a comprehensive breakdown of the **Python-based technology stack** for CoupleCal, including specific versions, justifications, and production readiness considerations.

---

## Technology Stack Overview

```mermaid
graph TB
    subgraph "Frontend Stack (Options)"
        NEXT[Next.js 14 + React 18]
        DJANGO_TEMPLATES[Django Templates + HTMX]
        STREAMLIT[Streamlit - For Admin/Analytics]
    end

    subgraph "Backend Stack - Python"
        FASTAPI[FastAPI 0.109+]
        UVICORN[Uvicorn 0.27+]
        SQLALCHEMY[SQLAlchemy 2.0+]
        ALEMBIC[Alembic 1.13+]
        PYDANTIC[Pydantic 2.6+]
        CELERY[Celery 5.3+]
    end

    subgraph "AI/ML Stack - Python"
        LANGCHAIN[LangChain 0.1+]
        OPENAI_PY[OpenAI Python SDK]
        ANTHROPIC_PY[Anthropic Python SDK]
        GOOGLE_AI_PY[Google Generative AI]
        PYTORCH[PyTorch 2.x]
        TRANSFORMERS[Hugging Face Transformers]
        OPENCV[OpenCV 4.9+]
        PYTESSERACT[PyTesseract 0.3+]
    end

    subgraph "Database Stack"
        POSTGRES[PostgreSQL 15.4]
        ASYNCPG[asyncpg - Async driver]
        REDIS_PY[Redis 7.x + redis-py/aioredis]
        PINECONE_PY[Pinecone Python Client]
        BOTO3[boto3 - AWS S3]
    end

    subgraph "Infrastructure Stack"
        ECS[AWS ECS Fargate]
        RDS[AWS RDS]
        ELASTICACHE[AWS ElastiCache]
        LAMBDA_PY[AWS Lambda - Python 3.11]
        SQS[AWS SQS]
        CLOUDWATCH[AWS CloudWatch]
    end

    subgraph "DevOps Stack"
        GITHUB[GitHub]
        GHA[GitHub Actions]
        DOCKER[Docker]
        POETRY[Poetry - Dependency Management]
        PYTEST[pytest - Testing]
        BLACK[black - Formatting]
        RUFF[ruff - Linting]
        MYPY[mypy - Type Checking]
    end
```

---

## Core Python Stack

### Python Version

**Version**: **Python 3.11.8** (or 3.12 for cutting edge)

**Justification**:
- **Performance**: 10-60% faster than Python 3.10 (PEP 659 - specializing adaptive interpreter)
- **Type Hints**: Improved type hint syntax (`|` instead of `Union`, `Self` type)
- **Error Messages**: Better error messages with precise locations
- **asyncio**: Performance improvements in async/await
- **LTS Support**: Security updates until October 2027

**Why not 3.12?**:
- Some libraries (PyTorch, TensorFlow) may lag in compatibility
- 3.11 is the sweet spot: fast + stable + widely supported

---

## Backend Framework Stack

### 1. FastAPI 0.109+

**Version**: 0.109.2

**Justification**:
- **Performance**: Fastest Python web framework (on par with Node.js/Go)
- **Async/Await**: Native async support for I/O-bound operations
- **Automatic API Docs**: OpenAPI (Swagger) and ReDoc auto-generated
- **Pydantic Integration**: Data validation using Pydantic models
- **Type Hints**: Leverages Python type hints for validation and IDE support
- **WebSocket Support**: Built-in WebSocket for real-time features
- **Dependency Injection**: Clean dependency injection system

**Alternatives Rejected**:
- **Django**: Too heavyweight for microservices, ORM tightly coupled, slower
- **Flask**: No built-in async support, manual validation, less modern
- **Tornado**: Less popular, smaller ecosystem
- **Sanic**: Fast but smaller community than FastAPI

**Configuration**:
```python
# main.py - FastAPI Service
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZIPMiddleware

app = FastAPI(
    title="CoupleCal Calendar Service",
    description="AI-first family scheduling platform",
    version="1.0.0",
    docs_url="/docs",  # Swagger UI
    redoc_url="/redoc",  # ReDoc
)

# Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://app.couplecal.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(GZIPMiddleware, minimum_size=1000)

# Example endpoint
@app.post("/events", response_model=EventResponse)
async def create_event(
    event: EventCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
) -> EventResponse:
    """Create a new calendar event"""
    # Business logic here
    return EventResponse(...)
```

---

### 2. Uvicorn 0.27+ (ASGI Server)

**Version**: 0.27.1

**Justification**:
- **ASGI**: Asynchronous Server Gateway Interface for FastAPI
- **Performance**: With uvloop and httptools, fastest Python server
- **Production-Ready**: Stable, widely used in production
- **HTTP/2**: Support for HTTP/2
- **WebSocket**: Full WebSocket support

**Running Uvicorn**:
```python
# For production
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4

# With uvloop (2-4x faster)
pip install uvicorn[standard]  # Includes uvloop, httptools

# Programmatic
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=False,  # Production
        workers=4,
        loop="uvloop",  # Faster event loop
        http="httptools",  # Faster HTTP parser
    )
```

**Alternative**: Gunicorn + Uvicorn workers
```bash
gunicorn main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

---

### 3. Pydantic 2.6+

**Version**: 2.6.1

**Justification**:
- **Data Validation**: Automatic validation of request/response data
- **Type Safety**: Runtime validation using Python type hints
- **Performance**: Pydantic v2 is 5-50x faster (Rust core)
- **Settings Management**: Environment variable management
- **JSON Schema**: Automatic JSON schema generation

**Example**:
```python
# schemas/event.py
from pydantic import BaseModel, Field, validator
from datetime import datetime
from uuid import UUID
from typing import Optional

class EventCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=500)
    description: Optional[str] = None
    start_time: datetime
    end_time: datetime
    event_type: str = Field(..., regex="^(work|class|pickup|dropoff|personal)$")

    @validator("end_time")
    def end_after_start(cls, v, values):
        if "start_time" in values and v <= values["start_time"]:
            raise ValueError("end_time must be after start_time")
        return v

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Piano Class",
                "start_time": "2025-11-12T16:00:00",
                "end_time": "2025-11-12T17:00:00",
                "event_type": "class"
            }
        }

class EventResponse(EventCreate):
    id: UUID
    family_id: UUID
    created_at: datetime

    class Config:
        from_attributes = True  # Pydantic v2 (was orm_mode in v1)
```

---

## Database & ORM Stack

### 1. SQLAlchemy 2.0.25+

**Version**: 2.0.25

**Justification**:
- **Async Support**: Native async/await with `AsyncSession`
- **Type Hints**: Improved type hinting in 2.0+
- **Mature**: Industry standard ORM for Python (15+ years)
- **Flexibility**: Can use ORM or raw SQL
- **Database Agnostic**: Works with PostgreSQL, MySQL, SQLite

**SQLAlchemy 2.0 Example**:
```python
# models/event.py
from sqlalchemy import Column, String, DateTime, ForeignKey, select
from sqlalchemy.dialects.postgresql import UUID as PGUUID
from sqlalchemy.orm import relationship, Mapped, mapped_column
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime
from uuid import UUID, uuid4
from typing import Optional

class Event(Base):
    __tablename__ = "events"

    # SQLAlchemy 2.0 style with Mapped
    id: Mapped[UUID] = mapped_column(PGUUID(as_uuid=True), primary_key=True, default=uuid4)
    family_id: Mapped[UUID] = mapped_column(PGUUID(as_uuid=True), ForeignKey("families.id"))
    title: Mapped[str] = mapped_column(String(500))
    description: Mapped[Optional[str]]
    start_time: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    end_time: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow)

    # Relationships
    family: Mapped["Family"] = relationship(back_populates="events")
    attendees: Mapped[list["EventAttendee"]] = relationship(back_populates="event")

# Async database operations
async def create_event(db: AsyncSession, event_data: EventCreate) -> Event:
    event = Event(**event_data.dict())
    db.add(event)
    await db.commit()
    await db.refresh(event)
    return event

async def get_events_by_family(db: AsyncSession, family_id: UUID) -> list[Event]:
    stmt = select(Event).where(Event.family_id == family_id)
    result = await db.execute(stmt)
    return result.scalars().all()
```

---

### 2. Alembic 1.13+ (Database Migrations)

**Version**: 1.13.1

**Justification**:
- **Version Control for DB**: Track database schema changes
- **Integrated with SQLAlchemy**: Uses SQLAlchemy models
- **Auto-generate Migrations**: Can detect model changes
- **Reversible**: Upgrade and downgrade support

**Usage**:
```bash
# Initialize Alembic
alembic init alembic

# Create migration
alembic revision --autogenerate -m "Create events table"

# Apply migrations
alembic upgrade head

# Rollback
alembic downgrade -1
```

**Migration Example**:
```python
# alembic/versions/001_create_events.py
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

def upgrade():
    op.create_table(
        'events',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('family_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('title', sa.String(500), nullable=False),
        sa.Column('start_time', sa.DateTime(timezone=True), nullable=False),
        sa.Column('end_time', sa.DateTime(timezone=True), nullable=False),
    )
    op.create_index('idx_events_family_start', 'events', ['family_id', 'start_time'])

def downgrade():
    op.drop_index('idx_events_family_start')
    op.drop_table('events')
```

---

### 3. asyncpg (PostgreSQL Async Driver)

**Version**: 0.29.0

**Justification**:
- **Fastest PostgreSQL Driver**: Written in Cython, 3x faster than psycopg2
- **Async/Await**: Native asyncio support
- **Type Conversion**: Automatic type conversion
- **Connection Pooling**: Built-in connection pooling

**SQLAlchemy + asyncpg**:
```python
# database.py
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker

DATABASE_URL = "postgresql+asyncpg://user:pass@localhost:5432/couplecal"

engine = create_async_engine(
    DATABASE_URL,
    echo=False,  # Set True for SQL logging
    pool_size=20,
    max_overflow=0,
    pool_pre_ping=True,
)

async_session_maker = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

async def get_db() -> AsyncSession:
    async with async_session_maker() as session:
        yield session
```

---

### 4. Redis Client (redis-py + aioredis)

**Version**: redis 5.0.1

**Justification**:
- **Official Python Client**: Maintained by Redis
- **Async Support**: `redis.asyncio` module for async operations
- **Comprehensive**: Supports all Redis features

**Usage**:
```python
# cache.py
import redis.asyncio as redis
from typing import Optional

class RedisCache:
    def __init__(self, url: str):
        self.redis = redis.from_url(url, encoding="utf-8", decode_responses=True)

    async def get(self, key: str) -> Optional[str]:
        return await self.redis.get(key)

    async def set(self, key: str, value: str, ttl: int = 3600):
        await self.redis.setex(key, ttl, value)

    async def delete(self, key: str):
        await self.redis.delete(key)

# Usage in FastAPI
from fastapi import Depends

async def get_redis() -> RedisCache:
    cache = RedisCache("redis://localhost:6379")
    try:
        yield cache
    finally:
        await cache.redis.close()

@app.get("/events/{event_id}")
async def get_event(
    event_id: UUID,
    cache: RedisCache = Depends(get_redis),
    db: AsyncSession = Depends(get_db)
):
    # Try cache first
    cached = await cache.get(f"event:{event_id}")
    if cached:
        return json.loads(cached)

    # Fetch from DB
    event = await get_event_by_id(db, event_id)
    await cache.set(f"event:{event_id}", event.json(), ttl=300)
    return event
```

---

## AI/ML Stack

### 1. LangChain 0.1.4+

**Version**: 0.1.4

**Justification**:
- **LLM Abstraction**: Unified interface for multiple LLM providers
- **Agent Framework**: Build autonomous AI agents
- **Prompt Management**: Template-based prompt engineering
- **Memory**: Conversation memory and context management
- **Chains**: Compose multiple LLM calls
- **Callbacks**: Monitoring and debugging hooks

**Example**:
```python
# ai/agents/voice_agent.py
from langchain.chat_models import ChatOpenAI, ChatAnthropic
from langchain.prompts import ChatPromptTemplate
from langchain.output_parsers import PydanticOutputParser
from pydantic import BaseModel

class VoiceCommandResult(BaseModel):
    intent: str
    entities: dict
    confidence: float

parser = PydanticOutputParser(pydantic_object=VoiceCommandResult)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a voice assistant for a family calendar app. Parse user commands."),
    ("system", "Current date: {current_date}. Family members: {family_members}."),
    ("user", "{voice_command}"),
    ("system", "Respond in JSON format:\n{format_instructions}")
])

class VoiceCommandAgent:
    def __init__(self):
        self.llm = ChatOpenAI(model="gpt-4-turbo", temperature=0)
        self.fallback_llm = ChatAnthropic(model="claude-3-5-sonnet-20241022")
        self.prompt = prompt

    async def parse_command(self, voice_command: str, context: dict) -> VoiceCommandResult:
        chain = self.prompt | self.llm | parser

        try:
            result = await chain.ainvoke({
                "voice_command": voice_command,
                "current_date": context["current_date"],
                "family_members": context["family_members"],
                "format_instructions": parser.get_format_instructions()
            })
            return result
        except Exception as e:
            # Fallback to Claude
            chain_fallback = self.prompt | self.fallback_llm | parser
            return await chain_fallback.ainvoke(...)
```

---

### 2. OpenAI Python SDK 1.10+

**Version**: 1.10.0

**Justification**:
- **Official SDK**: Maintained by OpenAI
- **Async Support**: Full async/await support
- **Streaming**: Stream responses for better UX
- **Function Calling**: Structured outputs
- **Vision API**: GPT-4 Vision for image-to-calendar

**Usage**:
```python
# ai/providers/openai_provider.py
from openai import AsyncOpenAI
import base64

client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))

async def extract_events_from_image(image_path: str) -> list[dict]:
    """Extract calendar events from image using GPT-4 Vision"""
    with open(image_path, "rb") as image_file:
        base64_image = base64.b64encode(image_file.read()).decode()

    response = await client.chat.completions.create(
        model="gpt-4-vision-preview",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": "Extract all calendar events from this image. Return JSON array."
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{base64_image}"
                        }
                    }
                ]
            }
        ],
        max_tokens=4096,
        response_format={"type": "json_object"}
    )

    return json.loads(response.choices[0].message.content)
```

---

### 3. PyTorch 2.2+ & Transformers 4.38+

**Version**: PyTorch 2.2.0, Transformers 4.38.0

**Justification**:
- **Local LLM**: Run Llama 3.1 70B locally as final fallback
- **Fine-tuning**: Fine-tune models for domain-specific tasks
- **Computer Vision**: Image preprocessing models
- **Hugging Face**: Access to thousands of pre-trained models

**Example**:
```python
# ai/providers/local_llm.py
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

class LocalLLM:
    def __init__(self, model_name: str = "meta-llama/Llama-3.1-70B-Instruct"):
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForCausalLM.from_pretrained(
            model_name,
            torch_dtype=torch.float16,
            device_map="auto",  # Automatic multi-GPU
            load_in_8bit=True,  # 8-bit quantization for memory
        )

    async def generate(self, prompt: str, max_tokens: int = 512) -> str:
        inputs = self.tokenizer(prompt, return_tensors="pt").to("cuda")

        with torch.no_grad():
            outputs = self.model.generate(
                **inputs,
                max_new_tokens=max_tokens,
                temperature=0.7,
                top_p=0.9,
                do_sample=True
            )

        response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        return response[len(prompt):]  # Remove prompt from response
```

---

### 4. OpenCV 4.9+ & Pytesseract 0.3+

**Version**: opencv-python 4.9.0, pytesseract 0.3.10

**Justification**:
- **Image Preprocessing**: Deskew, denoise, enhance contrast for OCR
- **OCR**: Extract text from calendar images
- **Computer Vision**: Shape detection, image segmentation

**Example**:
```python
# ai/vision/ocr.py
import cv2
import pytesseract
from PIL import Image
import numpy as np

class ImageProcessor:
    def preprocess_image(self, image_path: str) -> np.ndarray:
        """Preprocess image for better OCR"""
        img = cv2.imread(image_path)

        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        # Denoise
        denoised = cv2.fastNlMeansDenoising(gray)

        # Threshold (black text on white background)
        thresh = cv2.threshold(denoised, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]

        # Deskew (straighten image)
        coords = np.column_stack(np.where(thresh > 0))
        angle = cv2.minAreaRect(coords)[-1]
        if angle < -45:
            angle = -(90 + angle)
        else:
            angle = -angle

        (h, w) = thresh.shape[:2]
        center = (w // 2, h // 2)
        M = cv2.getRotationMatrix2D(center, angle, 1.0)
        rotated = cv2.warpAffine(thresh, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)

        return rotated

    def extract_text(self, image_path: str) -> str:
        """Extract text using Tesseract OCR"""
        processed = self.preprocess_image(image_path)
        text = pytesseract.image_to_string(processed, config='--psm 6')
        return text
```

---

## Background Tasks & Queue

### Celery 5.3.6+

**Version**: 5.3.6

**Justification**:
- **Distributed Task Queue**: For long-running tasks (image processing, email sending)
- **Async Workers**: Multiple workers for parallel processing
- **Scheduling**: Periodic tasks (daily summaries, reminder checks)
- **Retries**: Automatic retry on failure
- **Monitoring**: Flower for monitoring

**Configuration**:
```python
# celery_app.py
from celery import Celery
from celery.schedules import crontab

celery_app = Celery(
    "couplecal",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    task_track_started=True,
    task_time_limit=30 * 60,  # 30 minutes
)

# Periodic tasks
celery_app.conf.beat_schedule = {
    "generate-daily-summaries": {
        "task": "tasks.generate_daily_summaries",
        "schedule": crontab(hour=6, minute=0),  # 6 AM daily
    },
    "check-reminders": {
        "task": "tasks.check_reminders",
        "schedule": 60.0,  # Every minute
    },
    "carry-forward-tasks": {
        "task": "tasks.carry_forward_uncompleted_tasks",
        "schedule": crontab(hour=23, minute=59),  # 11:59 PM daily
    },
}

# Example task
@celery_app.task(bind=True, max_retries=3)
def process_calendar_image(self, image_id: str):
    try:
        # Process image (OCR + Vision LLM)
        processor = ImageProcessor()
        text = processor.extract_text(f"/tmp/{image_id}.jpg")
        events = await extract_events_from_image(f"/tmp/{image_id}.jpg")

        # Save to database
        # ...

        return {"status": "success", "events_count": len(events)}
    except Exception as exc:
        raise self.retry(exc=exc, countdown=60)  # Retry after 60 seconds
```

**Running Celery Worker**:
```bash
# Start worker
celery -A celery_app worker --loglevel=info --concurrency=4

# Start beat (scheduler)
celery -A celery_app beat --loglevel=info

# Monitor with Flower
celery -A celery_app flower
```

---

## Testing Stack

### pytest 7.4+ & pytest-asyncio 0.23+

**Version**: pytest 7.4.4, pytest-asyncio 0.23.3

**Justification**:
- **Industry Standard**: Most popular Python testing framework
- **Async Support**: pytest-asyncio for testing async functions
- **Fixtures**: Reusable test setup
- **Plugins**: Rich ecosystem of plugins
- **Coverage**: Integration with pytest-cov

**Example**:
```python
# tests/test_calendar_service.py
import pytest
from httpx import AsyncClient
from main import app
from database import get_db
from models import Event

@pytest.fixture
async def async_client():
    async with AsyncClient(app=app, base_url="http://test") as client:
        yield client

@pytest.fixture
async def db_session():
    # Setup test database
    async with async_session_maker() as session:
        yield session
    # Teardown

@pytest.mark.asyncio
async def test_create_event(async_client, db_session):
    event_data = {
        "title": "Test Event",
        "start_time": "2025-11-12T16:00:00",
        "end_time": "2025-11-12T17:00:00",
        "event_type": "personal"
    }

    response = await async_client.post("/events", json=event_data)

    assert response.status_code == 201
    assert response.json()["title"] == "Test Event"

@pytest.mark.asyncio
async def test_voice_command_parsing():
    agent = VoiceCommandAgent()
    result = await agent.parse_command(
        "Book a calendar for 4:30 to 6:30 for birthday party",
        context={"current_date": "2025-11-12", "family_members": ["John", "Jane"]}
    )

    assert result.intent == "ADD_CALENDAR_EVENT"
    assert result.entities["title"] == "birthday party"
    assert result.confidence > 0.9
```

---

## Code Quality & DevOps Tools

### 1. Poetry (Dependency Management)

**Version**: 1.7.1

**Justification**:
- **Modern**: Replaces requirements.txt, setuptools
- **Lock File**: Reproducible builds with poetry.lock
- **Virtual Environments**: Automatic venv management
- **Publishing**: Easy package publishing to PyPI

```bash
# Install Poetry
curl -sSL https://install.python-poetry.org | python3 -

# Initialize project
poetry init

# Add dependencies
poetry add fastapi uvicorn sqlalchemy

# Install dependencies
poetry install

# Run script
poetry run python main.py

# Add dev dependencies
poetry add --group dev pytest black ruff mypy
```

---

### 2. Black (Code Formatting)

**Version**: 23.12.1

**Justification**:
- **Opinionated**: No configuration needed
- **Consistent**: Everyone's code looks the same
- **Fast**: Written in Rust (via mypyc)

```bash
black .
black --check .  # CI/CD
```

---

### 3. Ruff (Linting)

**Version**: 0.1.13

**Justification**:
- **10-100x faster than Flake8**: Written in Rust
- **Replaces**: Flake8, isort, pydocstyle, pyupgrade
- **Auto-fix**: Can fix many issues automatically

```bash
ruff check .
ruff check --fix .
```

---

### 4. mypy (Type Checking)

**Version**: 1.8.0

**Justification**:
- **Static Type Checking**: Catch type errors before runtime
- **IDE Integration**: Better autocomplete
- **Gradual Typing**: Can add types incrementally

```bash
mypy src/
```

---

## pyproject.toml (Complete Example)

```toml
[tool.poetry]
name = "couplecal-calendar-service"
version = "1.0.0"
description = "AI-first family scheduling - Calendar Service"
authors = ["CoupleCal Team <team@couplecal.com>"]
readme = "README.md"
python = "^3.11"

[tool.poetry.dependencies]
python = "^3.11"
# Web Framework
fastapi = "^0.109.2"
uvicorn = {extras = ["standard"], version = "^0.27.1"}
# Database
sqlalchemy = {extras = ["asyncio"], version = "^2.0.25"}
alembic = "^1.13.1"
asyncpg = "^0.29.0"
# Validation
pydantic = "^2.6.1"
pydantic-settings = "^2.1.0"
# Auth
python-jose = {extras = ["cryptography"], version = "^3.3.0"}
passlib = {extras = ["bcrypt"], version = "^1.7.4"}
# Cache & Queue
redis = {extras = ["hiredis"], version = "^5.0.1"}
celery = {extras = ["redis"], version = "^5.3.6"}
# AI/ML
langchain = "^0.1.4"
openai = "^1.10.0"
anthropic = "^0.18.0"
google-generativeai = "^0.3.2"
torch = "^2.2.0"
transformers = "^4.38.0"
# Image Processing
opencv-python = "^4.9.0"
pytesseract = "^0.3.10"
pillow = "^10.2.0"
# Utilities
httpx = "^0.26.0"
python-multipart = "^0.0.6"
python-dotenv = "^1.0.0"
boto3 = "^1.34.34"
# Monitoring
prometheus-fastapi-instrumentator = "^6.1.0"
structlog = "^24.1.0"

[tool.poetry.group.dev.dependencies]
pytest = "^7.4.4"
pytest-asyncio = "^0.23.3"
pytest-cov = "^4.1.0"
httpx = "^0.26.0"  # For testing FastAPI
black = "^23.12.1"
ruff = "^0.1.13"
mypy = "^1.8.0"
ipython = "^8.20.0"

[tool.black]
line-length = 100
target-version = ["py311"]
include = '\.pyi?$'

[tool.ruff]
line-length = 100
target-version = "py311"
select = [
    "E",   # pycodestyle errors
    "W",   # pycodestyle warnings
    "F",   # pyflakes
    "I",   # isort
    "C",   # flake8-comprehensions
    "B",   # flake8-bugbear
]

[tool.mypy]
python_version = "3.11"
warn_return_any = true
warn_unused_configs = true
disallow_untyped_defs = true
plugins = ["pydantic.mypy"]

[tool.pytest.ini_options]
asyncio_mode = "auto"
testpaths = ["tests"]
python_files = ["test_*.py"]
python_functions = ["test_*"]

[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"
```

---

## Dockerfile (Python Service)

```dockerfile
# Dockerfile
FROM python:3.11-slim as base

# Install system dependencies
RUN apt-get update && apt-get install -y \
    tesseract-ocr \
    libpq-dev \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Install Poetry
RUN pip install --no-cache-dir poetry==1.7.1

WORKDIR /app

# Copy dependency files
COPY pyproject.toml poetry.lock ./

# Install dependencies
RUN poetry config virtualenvs.create false \
    && poetry install --no-interaction --no-ansi --no-root --only main

# Copy application code
COPY . .

# Install application
RUN poetry install --no-interaction --no-ansi --only-root

# Create non-root user
RUN adduser --disabled-password --gecos '' appuser
USER appuser

EXPOSE 8000

# Run uvicorn
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]
```

---

## Technology Stack Summary

| Layer | Technology | Version | Justification |
|-------|------------|---------|---------------|
| **Python** | Python | 3.11.8 | Performance, type hints, async improvements |
| **API Framework** | FastAPI | 0.109+ | Fastest Python framework, async, auto docs |
| **ASGI Server** | Uvicorn | 0.27+ | Production ASGI server with uvloop |
| **ORM** | SQLAlchemy | 2.0.25+ | Async support, type hints, mature |
| **Migrations** | Alembic | 1.13+ | SQLAlchemy integration, version control |
| **DB Driver** | asyncpg | 0.29+ | Fastest PostgreSQL driver, async |
| **Validation** | Pydantic | 2.6+ | v2 is 5-50x faster, type validation |
| **Redis Client** | redis-py | 5.0+ | Official client, async support |
| **Task Queue** | Celery | 5.3+ | Distributed tasks, scheduling |
| **AI Orchestration** | LangChain | 0.1.4+ | LLM abstraction, agents, chains |
| **LLM SDK** | openai, anthropic | Latest | Official Python SDKs |
| **ML Framework** | PyTorch | 2.2+ | Local LLM, fine-tuning |
| **Transformers** | transformers | 4.38+ | Hugging Face models |
| **Computer Vision** | OpenCV | 4.9+ | Image preprocessing |
| **OCR** | pytesseract | 0.3+ | Tesseract wrapper |
| **Testing** | pytest | 7.4+ | Industry standard, async support |
| **Formatting** | black | 23.12+ | Opinionated, consistent |
| **Linting** | ruff | 0.1+ | 10-100x faster than Flake8 |
| **Type Checking** | mypy | 1.8+ | Static type checking |
| **Dependency Mgmt** | Poetry | 1.7+ | Modern, lock file, venv management |

---

## Conclusion

This Python-native technology stack provides:

1. **Best-in-Class AI/ML**: LangChain, PyTorch, official LLM SDKs
2. **High Performance**: FastAPI with async/await, uvloop, asyncpg
3. **Type Safety**: Pydantic v2, mypy, SQLAlchemy 2.0 type hints
4. **Developer Experience**: Poetry, black, ruff, pytest
5. **Production-Ready**: Proven technologies at scale
6. **Rapid Development**: Python's extensive ecosystem

**Python Advantages for CoupleCal**:
- ✅ Unmatched AI/ML ecosystem (LangChain, PyTorch, Transformers, OpenCV)
- ✅ Rapid prototyping and iteration
- ✅ FastAPI performance rivals Node.js/Go
- ✅ Strong typing with Pydantic ensures data integrity
- ✅ All LLM providers have official Python SDKs
- ✅ Celery for robust background job processing
- ✅ Excellent testing and debugging tools

**Total Monthly Cost (same as before)**: ~$2,000-4,000/month for infrastructure
