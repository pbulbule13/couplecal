# CoupleCal: AI/LLM Agent Architecture

## Overview

CoupleCal's intelligence is powered by a **Multi-Agent AI System** where specialized agents handle different aspects of the application. This document details the AI architecture, agent responsibilities, fallback strategies, and implementation approach.

---

## AI Architecture Philosophy

### Core Principles
1. **Specialized Intelligence**: Each agent is optimized for a specific task domain
2. **Intelligent Fallback**: Multiple LLM providers with automatic failover
3. **Cost Optimization**: Caching, prompt optimization, and right-sizing models
4. **Context Awareness**: Agents maintain family context and history
5. **Continuous Learning**: Feedback loops for improving agent performance

---

## Multi-Agent System Architecture

```mermaid
graph TB
    subgraph "Client Requests"
        VOICE_REQ[Voice Command]
        IMAGE_REQ[Calendar Image]
        REMINDER_REQ[Reminder Request]
        SUMMARY_REQ[Summary Request]
        TASK_REQ[Task Request]
    end

    subgraph "AI Orchestrator"
        ORCHESTRATOR[AI Orchestrator<br/>- Request Routing<br/>- Context Management<br/>- Fallback Logic]
        CACHE[Response Cache<br/>Redis]
        CONTEXT[Context Store<br/>Vector DB]
    end

    subgraph "Specialized Agents"
        direction TB

        subgraph "Image-to-Calendar Agent"
            OCR[OCR Processor<br/>Tesseract/Azure CV]
            IMG_LLM[Vision LLM<br/>GPT-4 Vision/Claude]
            CAL_PARSER[Calendar Parser]
        end

        subgraph "Voice Command Agent"
            STT[Speech-to-Text<br/>Whisper/Azure]
            INTENT[Intent Classifier]
            VOICE_LLM[LLM Processor]
            ACTION[Action Executor]
        end

        subgraph "Smart Reminder Agent"
            REM_ANALYZER[Event Analyzer]
            REM_LLM[Reminder Generator]
            PERSONALIZE[Personalizer]
        end

        subgraph "Daily Summary Agent"
            SUM_COLLECTOR[Data Collector]
            SUM_LLM[Summary Generator]
            PRIORITY[Priority Ranker]
        end

        subgraph "Task Intelligence Agent"
            TASK_ANALYZER[Task Analyzer]
            TASK_LLM[LLM Processor]
            CARRYFORWARD[Carry-Forward Logic]
        end
    end

    subgraph "LLM Provider Pool"
        PRIMARY[Primary: GPT-4 Turbo]
        FALLBACK1[Fallback 1: Claude 3.5]
        FALLBACK2[Fallback 2: Gemini Pro]
        LOCAL[Fallback 3: Local Llama 3.1]
    end

    subgraph "Health Monitoring"
        HEALTH[Health Checker]
        CIRCUIT[Circuit Breaker]
        METRICS[Metrics Collector]
    end

    VOICE_REQ --> ORCHESTRATOR
    IMAGE_REQ --> ORCHESTRATOR
    REMINDER_REQ --> ORCHESTRATOR
    SUMMARY_REQ --> ORCHESTRATOR
    TASK_REQ --> ORCHESTRATOR

    ORCHESTRATOR --> CACHE
    ORCHESTRATOR --> CONTEXT

    ORCHESTRATOR --> OCR
    ORCHESTRATOR --> STT
    ORCHESTRATOR --> REM_ANALYZER
    ORCHESTRATOR --> SUM_COLLECTOR
    ORCHESTRATOR --> TASK_ANALYZER

    OCR --> IMG_LLM --> CAL_PARSER
    STT --> INTENT --> VOICE_LLM --> ACTION
    REM_ANALYZER --> REM_LLM --> PERSONALIZE
    SUM_COLLECTOR --> SUM_LLM --> PRIORITY
    TASK_ANALYZER --> TASK_LLM --> CARRYFORWARD

    IMG_LLM --> PRIMARY
    VOICE_LLM --> PRIMARY
    REM_LLM --> PRIMARY
    SUM_LLM --> PRIMARY
    TASK_LLM --> PRIMARY

    PRIMARY -.Failure.-> FALLBACK1
    FALLBACK1 -.Failure.-> FALLBACK2
    FALLBACK2 -.Failure.-> LOCAL

    HEALTH --> PRIMARY
    HEALTH --> FALLBACK1
    HEALTH --> FALLBACK2
    HEALTH --> LOCAL

    CIRCUIT --> HEALTH
    METRICS --> HEALTH
```

---

## Specialized AI Agents

### 1. Image-to-Calendar Agent (KEY DIFFERENTIATOR)

**Responsibility**: Convert photographed calendars into structured calendar events

**Pipeline**:
```mermaid
sequenceDiagram
    participant User
    participant API
    participant OCR_Agent
    participant Tesseract
    participant GPT4V
    participant Parser
    participant Calendar_DB

    User->>API: Upload calendar image
    API->>OCR_Agent: Process image

    OCR_Agent->>Tesseract: Extract text (OCR)
    Tesseract-->>OCR_Agent: Raw text + coordinates

    OCR_Agent->>GPT4V: Analyze with prompt:<br/>"Extract calendar events from this image.<br/>For each event, identify:<br/>- Event title<br/>- Start time<br/>- End time<br/>- Date<br/>- Any attendees/locations"

    GPT4V-->>OCR_Agent: Structured JSON response

    OCR_Agent->>Parser: Validate & normalize
    Parser->>Parser: Check date ranges<br/>Validate time formats<br/>Resolve ambiguities

    Parser-->>API: Structured events
    API->>Calendar_DB: Store events
    API-->>User: Success + event summary
```

**Technology Stack**:
- **OCR**: Tesseract OCR (open-source) + Azure Computer Vision (production)
- **Vision LLM**: GPT-4 Vision (primary), Claude 3.5 with vision (fallback)
- **Preprocessing**: OpenCV for image enhancement (deskew, denoise, contrast)

**Prompt Engineering**:
```
System: You are a calendar extraction specialist. Extract events from calendar images with high accuracy.

User: [Image of calendar]

Extract all events from this calendar image for the visible week. For each event, provide:
1. Event title (exact text)
2. Start date and time (ISO 8601 format)
3. End date and time (ISO 8601 format)
4. Location (if visible)
5. Attendees (if visible)
6. Event type (Meeting, Class, Pickup, Personal, etc.)

Respond ONLY with valid JSON in this format:
{
  "events": [
    {
      "title": "Piano Class",
      "start": "2025-11-12T16:00:00",
      "end": "2025-11-12T17:00:00",
      "location": "Music Academy",
      "attendees": ["Sarah"],
      "type": "Class"
    }
  ],
  "confidence": 0.95,
  "ambiguities": []
}
```

**Accuracy Improvements**:
- Few-shot learning with example calendar images
- Confidence scoring for each extracted event
- Human-in-the-loop for low-confidence events
- Fine-tuning on calendar image dataset

---

### 2. Voice Command Agent

**Responsibility**: Process natural language voice commands and execute actions

**Supported Commands**:
1. **Add Calendar Event**: "Book a calendar for 4:30 to 6:30 for Person A's birthday party"
2. **Add Task Reminder**: "Ask my wife to pick up my daughter at 3:30 because I'm in a meeting"
3. **Query Schedule**: "What's on my calendar tomorrow?"
4. **Update Event**: "Move the piano class to 5 PM"
5. **Complete Task**: "Mark laundry as done"

**Processing Pipeline**:
```mermaid
graph LR
    VOICE[Voice Input] --> STT[Speech-to-Text<br/>Whisper]
    STT --> INTENT[Intent Classification<br/>Few-shot GPT-4]
    INTENT --> EXTRACT[Entity Extraction<br/>LLM with Schema]
    EXTRACT --> VALIDATE[Validation & Disambiguation]
    VALIDATE --> EXECUTE[Action Execution]
    EXECUTE --> TTS[Text-to-Speech<br/>Confirmation]
    TTS --> USER[User]
```

**Intent Classification**:
```python
# Intents
INTENTS = [
    "ADD_CALENDAR_EVENT",
    "ADD_TASK",
    "QUERY_SCHEDULE",
    "UPDATE_EVENT",
    "COMPLETE_TASK",
    "GENERAL_QUESTION"
]

# Few-shot examples
examples = [
    {
        "input": "Book a calendar for 4:30 to 6:30 for birthday party",
        "intent": "ADD_CALENDAR_EVENT",
        "entities": {
            "start_time": "16:30",
            "end_time": "18:30",
            "title": "Birthday party"
        }
    },
    # ... more examples
]
```

**LLM Prompt**:
```
System: You are a voice assistant for a family calendar app. Parse user commands and extract structured data.

Context: User is {user_name}, speaking on {current_date} at {current_time}. Family members: {family_members}.

User: {voice_command_transcription}

Task: Classify the intent and extract entities in JSON format:
{
  "intent": "ADD_CALENDAR_EVENT | ADD_TASK | QUERY_SCHEDULE | UPDATE_EVENT | COMPLETE_TASK",
  "entities": {
    "title": "Event title",
    "start_time": "ISO 8601 datetime",
    "end_time": "ISO 8601 datetime",
    "assignee": "Family member name",
    "notes": "Additional context"
  },
  "confidence": 0.0-1.0,
  "clarification_needed": "Question to ask user if ambiguous"
}
```

**Disambiguation Logic**:
- If time is ambiguous (e.g., "tomorrow morning"), ask: "What time in the morning?"
- If assignee is unclear, ask: "Who should I assign this to?"
- If date is missing, assume: Today (if time is in future) or Tomorrow (if time has passed)

---

### 3. Smart Reminder Agent

**Responsibility**: Generate context-aware, actionable reminders

**Key Features**:
- **Role-based**: Knows who is responsible (Husband/Wife/Child)
- **Action-specific**: Clear instructions (e.g., "Pick up daughter at 3:30 PM")
- **Context-aware**: Considers traffic, past history, other commitments
- **Multi-modal**: Push, voice, smart speaker, SMS

**Reminder Generation Pipeline**:
```mermaid
graph TB
    EVENT[Calendar Event] --> ANALYZER[Event Analyzer]
    ANALYZER --> CONTEXT[Fetch Context:<br/>- User location<br/>- Traffic data<br/>- Past behavior<br/>- Other commitments]
    CONTEXT --> LLM[LLM: Generate Reminder]
    LLM --> PERSONALIZE[Personalize for User]
    PERSONALIZE --> SCHEDULE[Schedule Delivery]
    SCHEDULE --> DELIVER[Multi-channel Delivery]
```

**LLM Prompt for Reminder Generation**:
```
System: You are a family assistant creating reminders. Make them specific, actionable, and context-aware.

Context:
- Event: {event_details}
- Assignee: {assignee_name}
- Current location: {location}
- Traffic to destination: {traffic_info}
- Other commitments today: {other_events}

Task: Create a reminder for this event. Include:
1. Clear action item
2. Specific timing
3. Any preparation needed
4. Relevant context

Format:
{
  "reminder_text": "You need to pick up Sarah from soccer practice at 5:30 PM. Leave by 5:10 PM due to traffic.",
  "notification_time": "ISO 8601 datetime",
  "priority": "high | medium | low",
  "channels": ["push", "voice", "google_home"]
}
```

**Smart Timing**:
- **Pickups**: 15-30 minutes before (depending on traffic)
- **Online Classes**: 5 minutes before (enough time to set up laptop)
- **Tasks**: Intelligent scheduling based on user patterns
- **Coordination**: Extra time for complex handoffs

---

### 4. Daily Summary Agent

**Responsibility**: Generate concise daily and next-day summaries

**Summary Types**:
1. **Morning Summary**: "Here's your day ahead"
2. **Evening Summary**: "Tomorrow's schedule"
3. **On-Demand**: "What's happening today?"

**Summary Generation**:
```mermaid
graph LR
    REQUEST[Summary Request] --> COLLECT[Collect Data:<br/>- Calendar events<br/>- Pending tasks<br/>- Reminders]
    COLLECT --> ANALYZE[Analyze & Prioritize]
    ANALYZE --> LLM[LLM: Generate Summary]
    LLM --> FORMAT[Format for Channel:<br/>- Voice<br/>- Text<br/>- UI]
    FORMAT --> DELIVER[Deliver]
```

**LLM Prompt**:
```
System: You are a family assistant creating daily summaries. Be concise, prioritize important events, and highlight changes.

Context:
- Target user: {user_name}
- Date: {summary_date}
- Calendar events: {events_list}
- Pending tasks: {tasks_list}
- Recent changes: {changes_list}

Task: Create a daily summary. Include:
1. Morning/afternoon/evening breakdown
2. Key pickups and drop-offs
3. Urgent tasks
4. Any schedule changes or conflicts

Format for {channel}:
{
  "summary_text": "Good morning! You have 3 pickups today: Sarah at 3:30, ...",
  "highlights": ["Sarah's piano class moved to 5 PM", "Laundry task pending"],
  "priority_items": 3
}
```

**Prioritization Logic**:
- Pickups/Drop-offs: Highest priority
- Time-bound events: High priority
- Tasks with deadlines: Medium priority
- Routine tasks: Low priority

---

### 5. Task Intelligence Agent

**Responsibility**: Manage task lifecycle, carry-forward, and accountability

**Features**:
- **Smart Carry-Forward**: Uncompleted tasks move to next day
- **Dependency Tracking**: Tasks that depend on others
- **Accountability**: Track who failed to complete tasks
- **Priority Adjustment**: Re-prioritize based on delays

**Task Analysis**:
```mermaid
graph TB
    TASK[Task Created] --> ANALYZE[Analyze:<br/>- Complexity<br/>- Dependencies<br/>- Urgency]
    ANALYZE --> ASSIGN[Assign & Schedule]
    ASSIGN --> MONITOR[Monitor Progress]
    MONITOR --> COMPLETE{Completed?}
    COMPLETE -->|Yes| CLOSE[Close Task]
    COMPLETE -->|No| CHECK{End of Day?}
    CHECK -->|Yes| CARRYFORWARD[Carry Forward to Next Day]
    CHECK -->|No| MONITOR
    CARRYFORWARD --> ESCALATE[Escalate Priority]
    ESCALATE --> MONITOR
```

**LLM Prompt for Task Analysis**:
```
System: You are a task management assistant. Analyze tasks and provide recommendations.

Context:
- Task: {task_details}
- Assignee: {assignee_name}
- Created: {created_date}
- Attempts: {completion_attempts}

Task: Analyze this task and provide:
1. Estimated time to complete
2. Dependencies (if any)
3. Best time window today
4. Priority level
5. Recommendation if not completed

Format:
{
  "estimated_minutes": 30,
  "dependencies": [],
  "suggested_time": "After dinner (7-8 PM)",
  "priority": "medium",
  "carry_forward_strategy": "Increase priority to high if not done by EOD"
}
```

---

## LLM Provider Strategy

### Provider Pool

| Provider | Model | Use Case | Cost/1M Tokens | Latency |
|----------|-------|----------|----------------|---------|
| **OpenAI** | GPT-4 Turbo | Primary for all agents | $10 (input), $30 (output) | ~1-2s |
| **Anthropic** | Claude 3.5 Sonnet | Fallback 1 | $3 (input), $15 (output) | ~1-3s |
| **Google** | Gemini Pro | Fallback 2 | $0.50 (input), $1.50 (output) | ~2-4s |
| **Local** | Llama 3.1 70B | Fallback 3 (self-hosted) | GPU cost only | ~3-5s |

### Fallback Strategy

```mermaid
stateDiagram-v2
    [*] --> PrimaryLLM
    PrimaryLLM --> Success: Response received
    PrimaryLLM --> HealthCheck: Timeout/Error

    HealthCheck --> Fallback1: Primary unhealthy
    HealthCheck --> PrimaryLLM: Primary healthy (retry)

    Fallback1 --> Success: Response received
    Fallback1 --> Fallback2: Timeout/Error

    Fallback2 --> Success: Response received
    Fallback2 --> LocalLLM: Timeout/Error

    LocalLLM --> Success: Response received
    LocalLLM --> CriticalAlert: Final failure

    Success --> [*]
    CriticalAlert --> [*]
```

**Circuit Breaker Configuration**:
```python
circuit_breaker_config = {
    "failure_threshold": 5,  # Failures before opening circuit
    "timeout": 10,  # seconds
    "reset_timeout": 60,  # seconds before trying again
    "half_open_requests": 3  # test requests when half-open
}
```

**Health Monitoring**:
```python
class LLMHealthMonitor:
    def check_health(self, provider):
        metrics = {
            "latency": self.measure_latency(provider),
            "error_rate": self.get_error_rate(provider),
            "token_limit": self.check_rate_limits(provider),
            "cost": self.track_daily_cost(provider)
        }

        if metrics["error_rate"] > 0.1:  # 10% error rate
            return "UNHEALTHY"
        elif metrics["latency"] > 5:  # 5 seconds
            return "DEGRADED"
        else:
            return "HEALTHY"
```

---

## Cost Optimization Strategies

### 1. Intelligent Caching
```python
# Cache strategy
cache_rules = {
    "voice_intent": {
        "ttl": 60,  # seconds
        "key": "hash(transcription)"
    },
    "daily_summary": {
        "ttl": 3600,  # 1 hour
        "key": "user_id:date"
    },
    "reminder_generation": {
        "ttl": 300,  # 5 minutes
        "key": "event_id:assignee"
    }
}
```

### 2. Prompt Optimization
- Use concise system prompts
- Minimize token usage in context
- Use structured output (JSON mode)
- Batch similar requests

### 3. Model Right-Sizing
- Use GPT-4-Turbo for complex reasoning (image-to-calendar, disambiguation)
- Use GPT-3.5-Turbo for simple tasks (intent classification)
- Use Whisper (free) for speech-to-text
- Use local models for high-volume, low-complexity tasks

### 4. Request Batching
```python
# Batch reminder generation
async def generate_reminders_batch(events):
    prompt = f"Generate reminders for these {len(events)} events: {events}"
    return await llm.generate(prompt)  # Single API call
```

### Estimated Costs (Monthly for 2-person family)

| Operation | Avg/Day | Tokens/Op | Cost/Day | Cost/Month |
|-----------|---------|-----------|----------|------------|
| Voice commands | 10 | 500 | $0.20 | $6 |
| Image-to-calendar | 2 | 2000 | $0.12 | $3.60 |
| Smart reminders | 20 | 300 | $0.18 | $5.40 |
| Daily summaries | 2 | 800 | $0.05 | $1.50 |
| Task intelligence | 5 | 400 | $0.06 | $1.80 |
| **Total** | | | **$0.61** | **$18.30** |

**With caching (50% reduction)**: ~$9/month per family

---

## Context Management

### Vector Database Strategy

```mermaid
graph TB
    EVENT[New Event/Task] --> EMBED[Generate Embedding<br/>text-embedding-3-small]
    EMBED --> VECTOR[Store in Vector DB<br/>Pinecone/Weaviate]

    QUERY[User Query] --> EMBED2[Generate Query Embedding]
    EMBED2 --> SEARCH[Semantic Search]
    SEARCH --> VECTOR
    VECTOR --> RESULTS[Top K Results]
    RESULTS --> LLM[Augment LLM Context]
```

**Use Cases**:
- Semantic search: "When was the last piano class?"
- Context retrieval: "What usually happens on Tuesdays?"
- Pattern recognition: "Has this task been delayed before?"

**Embedding Strategy**:
```python
# Create embeddings for calendar events
def embed_event(event):
    text = f"{event.title} {event.description} {event.attendees} on {event.date}"
    embedding = openai.Embedding.create(
        model="text-embedding-3-small",
        input=text
    )
    return embedding

# Semantic search
def find_similar_events(query, top_k=5):
    query_embedding = embed_text(query)
    results = vector_db.search(query_embedding, top_k=top_k)
    return results
```

---

## Continuous Improvement

### Feedback Loop
```mermaid
graph LR
    USER[User Interaction] --> LOG[Log Interaction]
    LOG --> ANALYZE[Analyze Success/Failure]
    ANALYZE --> LABEL[Label Data]
    LABEL --> FINETUNE[Fine-tune Models]
    FINETUNE --> DEPLOY[Deploy Improved Model]
    DEPLOY --> USER
```

### Metrics to Track
1. **Accuracy**: % of correctly extracted calendar events
2. **Intent Classification**: % of correctly classified voice commands
3. **User Satisfaction**: Thumbs up/down on reminders
4. **Completion Rate**: % of tasks completed on time
5. **Fallback Rate**: % of requests using fallback LLMs

---

## Conclusion

The multi-agent AI architecture provides:
1. **Specialized intelligence** for each domain
2. **Zero-failure guarantee** through fallback strategies
3. **Cost optimization** through caching and right-sizing
4. **Scalability** through distributed agents
5. **Continuous improvement** through feedback loops

This architecture ensures CoupleCal delivers on its promise of **intelligent, reliable, voice-first family scheduling**.
