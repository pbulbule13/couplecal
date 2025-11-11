# CoupleCal: Data Models and Database Schema

## Overview

This document defines the data models, database schema, and data flow for CoupleCal. The system uses a polyglot persistence strategy with PostgreSQL as the primary database, Redis for caching, and a Vector Database for semantic search.

---

## Database Architecture

```mermaid
graph TB
    subgraph "Application Layer"
        API[API Services]
    end

    subgraph "Data Access Layer"
        ORM[Prisma ORM]
        REDIS_CLIENT[Redis Client]
        VECTOR_CLIENT[Vector DB Client]
    end

    subgraph "Data Storage Layer"
        subgraph "PostgreSQL - Primary Database"
            USERS[users]
            FAMILIES[families]
            EVENTS[events]
            TASKS[tasks]
            REMINDERS[reminders]
            IMAGES[calendar_images]
            INTEGRATIONS[integrations]
        end

        subgraph "Redis - Cache & Queue"
            SESSION[Sessions]
            CACHE[Response Cache]
            QUEUE[Job Queue]
        end

        subgraph "Vector DB - Embeddings"
            EVENT_EMBED[Event Embeddings]
            CONTEXT_EMBED[Context Embeddings]
        end

        subgraph "Object Storage - S3"
            IMG_STORE[Image Files]
        end
    end

    API --> ORM
    API --> REDIS_CLIENT
    API --> VECTOR_CLIENT

    ORM --> USERS
    ORM --> FAMILIES
    ORM --> EVENTS
    ORM --> TASKS
    ORM --> REMINDERS
    ORM --> IMAGES
    ORM --> INTEGRATIONS

    REDIS_CLIENT --> SESSION
    REDIS_CLIENT --> CACHE
    REDIS_CLIENT --> QUEUE

    VECTOR_CLIENT --> EVENT_EMBED
    VECTOR_CLIENT --> CONTEXT_EMBED

    IMAGES --> IMG_STORE
```

---

## PostgreSQL Schema

### Entity-Relationship Diagram

```mermaid
erDiagram
    FAMILIES ||--o{ USERS : has
    FAMILIES ||--o{ EVENTS : owns
    FAMILIES ||--o{ TASKS : manages
    FAMILIES ||--o{ CALENDAR_IMAGES : stores

    USERS ||--o{ EVENTS : creates
    USERS ||--o{ TASKS : assigns
    USERS ||--o{ REMINDERS : receives
    USERS ||--o{ INTEGRATIONS : configures

    EVENTS ||--o{ REMINDERS : triggers
    EVENTS ||--o{ EVENT_ATTENDEES : has

    TASKS ||--o{ TASK_COMPLETIONS : tracks

    FAMILIES {
        uuid id PK
        string name
        jsonb settings
        timestamp created_at
        timestamp updated_at
    }

    USERS {
        uuid id PK
        uuid family_id FK
        string email UK
        string password_hash
        string first_name
        string last_name
        enum role
        jsonb preferences
        timestamp created_at
        timestamp updated_at
    }

    EVENTS {
        uuid id PK
        uuid family_id FK
        uuid created_by FK
        string title
        text description
        timestamp start_time
        timestamp end_time
        enum event_type
        enum source
        uuid calendar_image_id FK
        jsonb metadata
        timestamp created_at
        timestamp updated_at
    }

    EVENT_ATTENDEES {
        uuid id PK
        uuid event_id FK
        uuid user_id FK
        enum role
        timestamp created_at
    }

    TASKS {
        uuid id PK
        uuid family_id FK
        uuid assigned_to FK
        uuid created_by FK
        string title
        text description
        enum priority
        enum status
        date due_date
        int carry_forward_count
        timestamp completed_at
        timestamp created_at
        timestamp updated_at
    }

    TASK_COMPLETIONS {
        uuid id PK
        uuid task_id FK
        uuid completed_by FK
        timestamp completed_at
    }

    REMINDERS {
        uuid id PK
        uuid event_id FK
        uuid task_id FK
        uuid user_id FK
        string title
        text message
        timestamp remind_at
        enum priority
        enum status
        jsonb channels
        timestamp sent_at
        timestamp created_at
    }

    CALENDAR_IMAGES {
        uuid id PK
        uuid family_id FK
        uuid uploaded_by FK
        string image_url
        enum processing_status
        jsonb extracted_events
        float confidence_score
        timestamp processed_at
        timestamp created_at
    }

    INTEGRATIONS {
        uuid id PK
        uuid user_id FK
        enum integration_type
        jsonb credentials
        jsonb settings
        boolean is_active
        timestamp last_synced_at
        timestamp created_at
        timestamp updated_at
    }
```

---

## Detailed Schema Definitions

### 1. Families Table

```sql
CREATE TABLE families (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    settings JSONB DEFAULT '{}',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Settings JSONB structure:
{
    "timezone": "America/New_York",
    "calendar_start_hour": 5,
    "reminder_preferences": {
        "lead_time_minutes": 15,
        "channels": ["push", "voice", "google_home"]
    },
    "voice_settings": {
        "voice_id": "en-US-Neural2-F",
        "speech_rate": 1.0
    }
}

CREATE INDEX idx_families_created_at ON families(created_at);
```

### 2. Users Table

```sql
CREATE TYPE user_role AS ENUM ('husband', 'wife', 'child', 'caregiver');

CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    family_id UUID NOT NULL REFERENCES families(id) ON DELETE CASCADE,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    role user_role NOT NULL,
    preferences JSONB DEFAULT '{}',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Preferences JSONB structure:
{
    "notification_preferences": {
        "email": true,
        "push": true,
        "voice": true,
        "sms": false
    },
    "default_reminder_time": 15,
    "voice_assistant": "alexa",
    "work_schedule": {
        "monday": {"type": "office", "start": "09:00", "end": "17:00"},
        "tuesday": {"type": "wfh", "start": "09:00", "end": "17:00"}
    }
}

CREATE INDEX idx_users_family_id ON users(family_id);
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_role ON users(role);
```

### 3. Events Table

```sql
CREATE TYPE event_type AS ENUM (
    'work',
    'class',
    'pickup',
    'dropoff',
    'appointment',
    'personal',
    'family',
    'other'
);

CREATE TYPE event_source AS ENUM (
    'manual',
    'voice',
    'image_extraction',
    'google_calendar',
    'recurring'
);

CREATE TABLE events (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    family_id UUID NOT NULL REFERENCES families(id) ON DELETE CASCADE,
    created_by UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    title VARCHAR(500) NOT NULL,
    description TEXT,
    start_time TIMESTAMP WITH TIME ZONE NOT NULL,
    end_time TIMESTAMP WITH TIME ZONE NOT NULL,
    event_type event_type NOT NULL DEFAULT 'other',
    source event_source NOT NULL DEFAULT 'manual',
    calendar_image_id UUID REFERENCES calendar_images(id) ON DELETE SET NULL,
    location VARCHAR(500),
    metadata JSONB DEFAULT '{}',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),

    CONSTRAINT valid_time_range CHECK (end_time > start_time)
);

-- Metadata JSONB structure:
{
    "recurrence": {
        "frequency": "weekly",
        "interval": 1,
        "days": ["monday", "wednesday"]
    },
    "extraction_confidence": 0.95,
    "original_text": "Piano Class 4:00 PM - 5:00 PM",
    "color": "#FF5733",
    "external_event_id": "google_calendar_xyz123"
}

CREATE INDEX idx_events_family_id ON events(family_id);
CREATE INDEX idx_events_start_time ON events(start_time);
CREATE INDEX idx_events_end_time ON events(end_time);
CREATE INDEX idx_events_type ON events(event_type);
CREATE INDEX idx_events_source ON events(source);
CREATE INDEX idx_events_time_range ON events(start_time, end_time);
```

### 4. Event Attendees Table

```sql
CREATE TYPE attendee_role AS ENUM ('organizer', 'responsible', 'participant');

CREATE TABLE event_attendees (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    event_id UUID NOT NULL REFERENCES events(id) ON DELETE CASCADE,
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    role attendee_role NOT NULL DEFAULT 'participant',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),

    UNIQUE(event_id, user_id)
);

CREATE INDEX idx_event_attendees_event_id ON event_attendees(event_id);
CREATE INDEX idx_event_attendees_user_id ON event_attendees(user_id);
CREATE INDEX idx_event_attendees_role ON event_attendees(role);
```

### 5. Tasks Table

```sql
CREATE TYPE task_priority AS ENUM ('low', 'medium', 'high', 'urgent');
CREATE TYPE task_status AS ENUM ('pending', 'in_progress', 'completed', 'cancelled', 'carried_forward');

CREATE TABLE tasks (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    family_id UUID NOT NULL REFERENCES families(id) ON DELETE CASCADE,
    assigned_to UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    created_by UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    title VARCHAR(500) NOT NULL,
    description TEXT,
    priority task_priority NOT NULL DEFAULT 'medium',
    status task_status NOT NULL DEFAULT 'pending',
    due_date DATE,
    carry_forward_count INT DEFAULT 0,
    completed_at TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX idx_tasks_family_id ON tasks(family_id);
CREATE INDEX idx_tasks_assigned_to ON tasks(assigned_to);
CREATE INDEX idx_tasks_status ON tasks(status);
CREATE INDEX idx_tasks_priority ON tasks(priority);
CREATE INDEX idx_tasks_due_date ON tasks(due_date);
CREATE INDEX idx_tasks_carry_forward ON tasks(carry_forward_count) WHERE carry_forward_count > 0;
```

### 6. Task Completions Table

```sql
CREATE TABLE task_completions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    task_id UUID NOT NULL REFERENCES tasks(id) ON DELETE CASCADE,
    completed_by UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    completed_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX idx_task_completions_task_id ON task_completions(task_id);
CREATE INDEX idx_task_completions_completed_by ON task_completions(completed_by);
```

### 7. Reminders Table

```sql
CREATE TYPE reminder_priority AS ENUM ('low', 'medium', 'high', 'critical');
CREATE TYPE reminder_status AS ENUM ('scheduled', 'sent', 'delivered', 'failed', 'cancelled');

CREATE TABLE reminders (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    event_id UUID REFERENCES events(id) ON DELETE CASCADE,
    task_id UUID REFERENCES tasks(id) ON DELETE CASCADE,
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    title VARCHAR(500) NOT NULL,
    message TEXT NOT NULL,
    remind_at TIMESTAMP WITH TIME ZONE NOT NULL,
    priority reminder_priority NOT NULL DEFAULT 'medium',
    status reminder_status NOT NULL DEFAULT 'scheduled',
    channels JSONB NOT NULL DEFAULT '["push"]',
    sent_at TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),

    CONSTRAINT event_or_task CHECK (
        (event_id IS NOT NULL AND task_id IS NULL) OR
        (event_id IS NULL AND task_id IS NOT NULL)
    )
);

-- Channels JSONB structure:
["push", "voice", "google_home", "alexa", "sms"]

CREATE INDEX idx_reminders_user_id ON reminders(user_id);
CREATE INDEX idx_reminders_event_id ON reminders(event_id);
CREATE INDEX idx_reminders_task_id ON reminders(task_id);
CREATE INDEX idx_reminders_remind_at ON reminders(remind_at);
CREATE INDEX idx_reminders_status ON reminders(status);
CREATE INDEX idx_reminders_pending ON reminders(remind_at) WHERE status = 'scheduled';
```

### 8. Calendar Images Table

```sql
CREATE TYPE image_processing_status AS ENUM (
    'uploaded',
    'processing',
    'completed',
    'failed',
    'manual_review'
);

CREATE TABLE calendar_images (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    family_id UUID NOT NULL REFERENCES families(id) ON DELETE CASCADE,
    uploaded_by UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    image_url VARCHAR(1000) NOT NULL,
    processing_status image_processing_status NOT NULL DEFAULT 'uploaded',
    extracted_events JSONB,
    confidence_score FLOAT,
    error_message TEXT,
    processed_at TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Extracted events JSONB structure:
{
    "events": [
        {
            "title": "Piano Class",
            "start": "2025-11-12T16:00:00Z",
            "end": "2025-11-12T17:00:00Z",
            "confidence": 0.95
        }
    ],
    "processing_metadata": {
        "ocr_provider": "azure_cv",
        "llm_model": "gpt-4-vision",
        "processing_time_ms": 3500
    }
}

CREATE INDEX idx_calendar_images_family_id ON calendar_images(family_id);
CREATE INDEX idx_calendar_images_status ON calendar_images(processing_status);
CREATE INDEX idx_calendar_images_uploaded_by ON calendar_images(uploaded_by);
```

### 9. Integrations Table

```sql
CREATE TYPE integration_type AS ENUM (
    'google_calendar',
    'outlook_calendar',
    'alexa',
    'google_home',
    'apple_calendar'
);

CREATE TABLE integrations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    integration_type integration_type NOT NULL,
    credentials JSONB NOT NULL,  -- Encrypted
    settings JSONB DEFAULT '{}',
    is_active BOOLEAN DEFAULT TRUE,
    last_synced_at TIMESTAMP WITH TIME ZONE,
    last_sync_status VARCHAR(50),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),

    UNIQUE(user_id, integration_type)
);

-- Credentials JSONB structure (encrypted):
{
    "access_token": "encrypted_token",
    "refresh_token": "encrypted_token",
    "expires_at": "2025-12-31T23:59:59Z"
}

-- Settings JSONB structure:
{
    "sync_direction": "bidirectional",
    "calendar_ids": ["primary", "work"],
    "auto_sync": true,
    "sync_interval_minutes": 15
}

CREATE INDEX idx_integrations_user_id ON integrations(user_id);
CREATE INDEX idx_integrations_type ON integrations(integration_type);
CREATE INDEX idx_integrations_active ON integrations(is_active);
```

---

## Redis Data Structures

### 1. Session Management

```redis
# Session key pattern: session:{session_id}
# TTL: 24 hours

session:abc123xyz = {
    "user_id": "uuid",
    "family_id": "uuid",
    "created_at": "2025-11-10T12:00:00Z",
    "last_activity": "2025-11-10T12:30:00Z",
    "ip_address": "192.168.1.1",
    "user_agent": "Mozilla/5.0..."
}
```

### 2. Response Cache

```redis
# Voice intent cache
# Key pattern: voice_intent:{hash(transcription)}
# TTL: 60 seconds

voice_intent:abc123 = {
    "intent": "ADD_CALENDAR_EVENT",
    "entities": {...},
    "confidence": 0.95,
    "cached_at": "2025-11-10T12:00:00Z"
}

# Daily summary cache
# Key pattern: daily_summary:{user_id}:{date}
# TTL: 1 hour

daily_summary:user123:2025-11-10 = {
    "summary_text": "You have 5 events today...",
    "highlights": [...],
    "generated_at": "2025-11-10T06:00:00Z"
}
```

### 3. Job Queue

```redis
# Reminder job queue
# Data structure: Sorted Set
# Score: Unix timestamp of remind_at

reminder_queue = [
    {
        "score": 1699632000,
        "value": "{\"reminder_id\": \"uuid\", \"user_id\": \"uuid\"}"
    }
]
```

### 4. Rate Limiting

```redis
# Rate limit key pattern: rate_limit:{user_id}:{endpoint}
# TTL: 1 minute

rate_limit:user123:/api/voice = {
    "count": 5,
    "window_start": "2025-11-10T12:00:00Z"
}
```

---

## Vector Database Schema

### Pinecone Index Configuration

```python
# Index: couplecal-events
index_config = {
    "dimension": 1536,  # OpenAI text-embedding-3-small
    "metric": "cosine",
    "pod_type": "p1.x1"
}

# Vector metadata structure
vector_metadata = {
    "id": "event_uuid",
    "family_id": "family_uuid",
    "title": "Piano Class",
    "start_time": "2025-11-12T16:00:00Z",
    "event_type": "class",
    "attendees": ["Sarah"],
    "full_text": "Piano Class at Music Academy on Tuesday 4PM with Sarah"
}
```

### Semantic Search Queries

```python
# Example: Find similar events
query = "when was the last piano lesson?"
query_embedding = embed_text(query)

results = index.query(
    vector=query_embedding,
    top_k=5,
    filter={"family_id": "family_uuid"},
    include_metadata=True
)
```

---

## Data Flow Diagrams

### 1. Voice Command to Event Creation

```mermaid
sequenceDiagram
    participant User
    participant API
    participant Voice_Service
    participant AI_Agent
    participant Event_Service
    participant PostgreSQL
    participant Redis
    participant Vector_DB

    User->>API: POST /api/voice/command<br/>{audio: blob}
    API->>Voice_Service: Process voice
    Voice_Service->>AI_Agent: Transcribe + Extract intent
    AI_Agent-->>Voice_Service: {intent, entities}

    Voice_Service->>Redis: Check cache
    Redis-->>Voice_Service: Cache miss

    Voice_Service->>Event_Service: Create event {title, start, end}
    Event_Service->>PostgreSQL: INSERT INTO events
    PostgreSQL-->>Event_Service: Event created

    Event_Service->>Vector_DB: Store embedding
    Vector_DB-->>Event_Service: Stored

    Event_Service-->>API: {event_id, confirmation}
    API-->>User: Voice: "Event created successfully"
```

### 2. Image-to-Calendar Processing

```mermaid
sequenceDiagram
    participant User
    participant API
    participant Image_Service
    participant S3
    participant OCR_Agent
    participant Event_Service
    participant PostgreSQL
    participant Notification

    User->>API: POST /api/calendar/upload<br/>{image: file}
    API->>Image_Service: Process image
    Image_Service->>S3: Upload image
    S3-->>Image_Service: {image_url}

    Image_Service->>PostgreSQL: INSERT INTO calendar_images<br/>{status: 'uploaded'}
    PostgreSQL-->>Image_Service: {image_id}

    Image_Service->>OCR_Agent: Extract events (async)
    OCR_Agent->>OCR_Agent: OCR + Vision LLM
    OCR_Agent-->>Image_Service: {extracted_events, confidence}

    Image_Service->>PostgreSQL: UPDATE calendar_images<br/>{status: 'completed'}

    loop For each extracted event
        Image_Service->>Event_Service: Create event
        Event_Service->>PostgreSQL: INSERT INTO events
    end

    Image_Service->>Notification: Notify user of completion
    Notification-->>User: "5 events extracted successfully"
```

### 3. Smart Reminder Generation

```mermaid
sequenceDiagram
    participant Scheduler
    participant Reminder_Service
    participant AI_Agent
    participant PostgreSQL
    participant Redis
    participant Notification_Service
    participant User

    Scheduler->>Reminder_Service: Check events for reminders
    Reminder_Service->>PostgreSQL: SELECT events WHERE<br/>start_time BETWEEN NOW() AND NOW()+24h

    loop For each event
        Reminder_Service->>AI_Agent: Generate smart reminder<br/>{event, user_context}
        AI_Agent-->>Reminder_Service: {reminder_text, timing, channels}

        Reminder_Service->>PostgreSQL: INSERT INTO reminders
        Reminder_Service->>Redis: Add to reminder_queue
    end

    Scheduler->>Redis: Check reminder_queue
    Redis-->>Scheduler: Due reminders

    loop For each due reminder
        Scheduler->>Notification_Service: Send reminder
        Notification_Service->>User: Push/Voice/Smart Speaker
        Notification_Service->>PostgreSQL: UPDATE reminders<br/>{status: 'sent'}
    end
```

---

## Data Retention and Archival

### Retention Policy

| Data Type | Retention Period | Archive Strategy |
|-----------|-----------------|------------------|
| Events | 2 years active | Archive to cold storage after 2 years |
| Tasks | 1 year active | Delete after 1 year if completed |
| Reminders | 90 days | Delete after delivery + 90 days |
| Calendar Images | 6 months | Archive to Glacier after 6 months |
| Logs | 30 days hot, 90 days warm | Compress and archive after 30 days |
| Audit Trail | 7 years | Compliance requirement |

### Archival Process

```sql
-- Monthly archival job
CREATE TABLE events_archive (LIKE events INCLUDING ALL);

-- Move old events
INSERT INTO events_archive
SELECT * FROM events
WHERE start_time < NOW() - INTERVAL '2 years';

-- Delete archived events
DELETE FROM events
WHERE start_time < NOW() - INTERVAL '2 years';
```

---

## Database Performance Optimization

### 1. Indexing Strategy
- **Primary keys**: UUID with B-tree index
- **Foreign keys**: Indexed for join performance
- **Time-based queries**: Composite index on (family_id, start_time)
- **Partial indexes**: For frequently filtered statuses

### 2. Query Optimization
```sql
-- Example: Get today's events for a family
EXPLAIN ANALYZE
SELECT e.*, u.first_name, u.last_name
FROM events e
JOIN event_attendees ea ON e.id = ea.event_id
JOIN users u ON ea.user_id = u.id
WHERE e.family_id = $1
  AND e.start_time::date = CURRENT_DATE
ORDER BY e.start_time;

-- Optimization: Materialized view for daily events
CREATE MATERIALIZED VIEW daily_events AS
SELECT
    e.family_id,
    e.start_time::date as event_date,
    e.*,
    array_agg(u.first_name) as attendee_names
FROM events e
JOIN event_attendees ea ON e.id = ea.event_id
JOIN users u ON ea.user_id = u.id
WHERE e.start_time > NOW() - INTERVAL '7 days'
GROUP BY e.id, e.family_id, event_date;

-- Refresh daily
REFRESH MATERIALIZED VIEW CONCURRENTLY daily_events;
```

### 3. Connection Pooling
```python
# Prisma connection pool configuration
datasource db {
  provider = "postgresql"
  url      = env("DATABASE_URL")

  # Connection pool settings
  connection_limit = 20
  pool_timeout     = 30
  schema          = "public"
}
```

### 4. Read Replicas
- Primary database: Write operations
- Read replicas (2): Read-heavy operations (dashboards, summaries)
- Replication lag monitoring: Alert if > 5 seconds

---

## Data Security

### 1. Encryption
- **At rest**: PostgreSQL with pg_crypto extension
- **In transit**: TLS 1.3 for all connections
- **Sensitive fields**: Application-level encryption for credentials

### 2. Access Control
```sql
-- Read-only user for analytics
CREATE USER analytics_readonly WITH PASSWORD 'secure_password';
GRANT CONNECT ON DATABASE couplecal TO analytics_readonly;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO analytics_readonly;

-- Application user with limited permissions
CREATE USER couplecal_app WITH PASSWORD 'secure_password';
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO couplecal_app;
```

### 3. Audit Logging
```sql
-- Audit log table
CREATE TABLE audit_log (
    id SERIAL PRIMARY KEY,
    table_name VARCHAR(100),
    operation VARCHAR(10),
    user_id UUID,
    old_data JSONB,
    new_data JSONB,
    changed_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Trigger for events table
CREATE TRIGGER events_audit
AFTER INSERT OR UPDATE OR DELETE ON events
FOR EACH ROW EXECUTE FUNCTION audit_log_trigger();
```

---

## Conclusion

This data model provides:
1. **Normalized schema** for data integrity
2. **Optimized indexes** for query performance
3. **Polyglot persistence** for different data types
4. **Scalability** through read replicas and caching
5. **Security** through encryption and access control

The schema is designed to support all functional requirements while maintaining high performance and reliability for a production system.
