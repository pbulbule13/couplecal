# CoupleCal: User Flows and Sequence Diagrams

## Overview

This document provides detailed sequence diagrams for key user flows in CoupleCal. Each flow demonstrates the interaction between components, data flow, and system behavior.

---

## Table of Contents

1. [Voice Command Flow - Add Calendar Event](#1-voice-command-flow---add-calendar-event)
2. [Image-to-Calendar Extraction Flow](#2-image-to-calendar-extraction-flow)
3. [Smart Reminder Generation and Delivery](#3-smart-reminder-generation-and-delivery)
4. [Daily Summary Generation](#4-daily-summary-generation)
5. [Task Carry-Forward Flow](#5-task-carry-forward-flow)
6. [Multi-Calendar Synchronization](#6-multi-calendar-synchronization)
7. [Google Home/Alexa Reminder Delivery](#7-google-homealex-reminder-delivery)
8. [Authentication and Session Management](#8-authentication-and-session-management)

---

## 1. Voice Command Flow - Add Calendar Event

### User Story
*As a busy parent driving, I want to add a calendar event using voice, so I can schedule events hands-free.*

### Flow Diagram

```mermaid
sequenceDiagram
    autonumber
    participant User
    participant Web_UI
    participant API_Gateway
    participant Voice_Service
    participant STT_Service
    participant AI_Agent
    participant LLM_Primary
    participant LLM_Fallback
    participant Calendar_Service
    participant Notification_Service
    participant PostgreSQL
    participant Redis
    participant Vector_DB

    User->>Web_UI: Click "Full Voice Mode"
    Web_UI->>Web_UI: Activate microphone
    Web_UI-->>User: "Listening..."

    User->>Web_UI: "Book a calendar for 4:30 to 6:30 for Person A birthday party"
    Web_UI->>API_Gateway: POST /api/voice/command<br/>{audio_blob, user_id}

    API_Gateway->>Voice_Service: Process voice command
    Voice_Service->>STT_Service: Transcribe audio (Whisper)
    STT_Service-->>Voice_Service: "Book a calendar for 4:30 to 6:30 for Person A birthday party"

    Voice_Service->>Redis: Check cache for similar command
    Redis-->>Voice_Service: Cache miss

    Voice_Service->>AI_Agent: Parse command
    AI_Agent->>Vector_DB: Retrieve context (past events, family members)
    Vector_DB-->>AI_Agent: Context data

    AI_Agent->>LLM_Primary: Generate intent + entities
    Note over AI_Agent,LLM_Primary: Prompt: "Extract calendar event details..."

    alt LLM Primary Success
        LLM_Primary-->>AI_Agent: {intent: "ADD_EVENT", entities: {...}}
    else LLM Primary Failure
        LLM_Primary--xAI_Agent: Timeout/Error
        AI_Agent->>LLM_Fallback: Retry with fallback LLM
        LLM_Fallback-->>AI_Agent: {intent: "ADD_EVENT", entities: {...}}
    end

    AI_Agent->>AI_Agent: Validate entities
    Note over AI_Agent: Check: date/time valid, title not empty

    alt Ambiguous Input
        AI_Agent-->>Voice_Service: {clarification_needed: "Which day?"}
        Voice_Service-->>Web_UI: TTS: "Which day did you mean?"
        Web_UI-->>User: Play audio
        User->>Web_UI: "Tomorrow"
        Note over User,AI_Agent: Repeat process with additional context
    else Clear Input
        AI_Agent-->>Voice_Service: {intent, entities, confidence: 0.95}
    end

    Voice_Service->>Calendar_Service: POST /api/events<br/>{title, start, end, created_by}
    Calendar_Service->>PostgreSQL: BEGIN TRANSACTION
    Calendar_Service->>PostgreSQL: INSERT INTO events
    PostgreSQL-->>Calendar_Service: {event_id}

    Calendar_Service->>Vector_DB: Store event embedding
    Vector_DB-->>Calendar_Service: Stored

    Calendar_Service->>Notification_Service: Generate reminder for event
    Notification_Service->>PostgreSQL: INSERT INTO reminders
    PostgreSQL-->>Notification_Service: {reminder_id}

    Calendar_Service->>PostgreSQL: COMMIT TRANSACTION

    Calendar_Service->>Redis: Invalidate user's calendar cache
    Redis-->>Calendar_Service: Cache cleared

    Calendar_Service-->>Voice_Service: {event_id, event_details}
    Voice_Service->>Voice_Service: Generate confirmation (TTS)
    Voice_Service-->>API_Gateway: {success: true, audio: confirmation_blob}

    API_Gateway-->>Web_UI: {success, audio}
    Web_UI-->>User: Play audio: "Event created for tomorrow 4:30 to 6:30 PM - Person A birthday party"

    Note over Web_UI: Update UI with new event
    Web_UI->>Web_UI: Refresh calendar display
```

### Key Decision Points

1. **Cache Check (Step 6)**: Reduces LLM API calls by 40-60% for repeated commands
2. **LLM Fallback (Steps 11-14)**: Ensures zero-failure operation
3. **Clarification Loop (Steps 16-20)**: Handles ambiguous inputs gracefully
4. **Transaction (Steps 24-30)**: Ensures data consistency
5. **Cache Invalidation (Step 31)**: Ensures UI shows updated data immediately

---

## 2. Image-to-Calendar Extraction Flow

### User Story
*As a user, I want to photograph my office calendar (which I can't share) and have events automatically extracted and added to CoupleCal.*

### Flow Diagram

```mermaid
sequenceDiagram
    autonumber
    participant User
    participant Web_UI
    participant API_Gateway
    participant Image_Service
    participant S3
    participant OCR_Service
    participant Vision_LLM
    participant Parser
    participant Calendar_Service
    participant PostgreSQL
    participant Notification_Service

    User->>Web_UI: Click "Upload Calendar Photo"
    Web_UI->>Web_UI: Open camera/file picker
    User->>Web_UI: Select/capture image

    Web_UI->>API_Gateway: POST /api/calendar/upload<br/>{image: file, family_id}
    API_Gateway->>Image_Service: Process image upload

    Image_Service->>S3: Upload original image
    S3-->>Image_Service: {image_url, s3_key}

    Image_Service->>PostgreSQL: INSERT INTO calendar_images<br/>{status: 'uploaded', image_url}
    PostgreSQL-->>Image_Service: {image_id}

    Image_Service-->>API_Gateway: {image_id, status: 'processing'}
    API_Gateway-->>Web_UI: Upload success
    Web_UI-->>User: "Processing image... this may take 30 seconds"

    Note over Image_Service: Async background job starts

    Image_Service->>Image_Service: Preprocess image<br/>(deskew, denoise, enhance contrast)

    Image_Service->>OCR_Service: Extract text (Tesseract/Azure CV)
    OCR_Service->>OCR_Service: Perform OCR with bounding boxes
    OCR_Service-->>Image_Service: {text_blocks: [{text, x, y, confidence}]}

    Image_Service->>Vision_LLM: POST with image + OCR data
    Note over Image_Service,Vision_LLM: Prompt: "Extract calendar events from this image.<br/>OCR detected: {ocr_text}.<br/>Return structured JSON."

    Vision_LLM->>Vision_LLM: Analyze image + text
    Vision_LLM-->>Image_Service: {events: [{title, start, end, confidence}]}

    Image_Service->>Parser: Validate extracted events
    Parser->>Parser: Check date/time validity
    Parser->>Parser: Resolve ambiguities (AM/PM, year)
    Parser->>Parser: Detect overlapping events

    alt Low Confidence Events
        Parser->>PostgreSQL: UPDATE calendar_images<br/>{status: 'manual_review'}
        Parser->>Notification_Service: Notify user for manual review
        Notification_Service-->>User: "Some events need review"
    else High Confidence Events
        loop For each extracted event
            Parser->>Calendar_Service: POST /api/events<br/>{title, start, end, source: 'image_extraction'}
            Calendar_Service->>PostgreSQL: INSERT INTO events<br/>{calendar_image_id}
            PostgreSQL-->>Calendar_Service: {event_id}
        end

        Parser->>PostgreSQL: UPDATE calendar_images<br/>{status: 'completed', extracted_events, confidence_score}

        Parser->>Notification_Service: Notify completion
        Notification_Service-->>User: "Successfully extracted 7 events from your calendar"
    end

    Web_UI->>API_Gateway: GET /api/calendar/images/{image_id}
    API_Gateway->>Image_Service: Fetch status
    Image_Service->>PostgreSQL: SELECT FROM calendar_images
    PostgreSQL-->>Image_Service: {status, extracted_events}
    Image_Service-->>API_Gateway: {status: 'completed', events: [...]}
    API_Gateway-->>Web_UI: Event data

    Web_UI->>Web_UI: Display extracted events with edit option
    Web_UI-->>User: Show events with confidence scores
```

### Key Technical Decisions

1. **Async Processing (Step 12)**: Prevents UI blocking for slow operations
2. **Preprocessing (Step 13)**: Improves OCR accuracy by 15-25%
3. **Dual Analysis (Steps 14-17)**: OCR + Vision LLM for higher accuracy
4. **Manual Review Option (Steps 21-23)**: Human-in-the-loop for low confidence
5. **Confidence Scoring (Step 20)**: Each event has confidence metric for transparency

### Performance Metrics

- **Average Processing Time**: 15-30 seconds per image
- **Accuracy**: 90-95% for well-lit, clear images
- **Throughput**: 20 concurrent image processing jobs

---

## 3. Smart Reminder Generation and Delivery

### User Story
*As a parent, I want to receive timely, specific reminders for pickups and classes, so I never forget important commitments.*

### Flow Diagram

```mermaid
sequenceDiagram
    autonumber
    participant Scheduler
    participant Reminder_Service
    participant Calendar_Service
    participant AI_Agent
    participant LLM
    participant Location_Service
    participant Traffic_API
    participant PostgreSQL
    participant Redis
    participant Notification_Service
    participant Push_Service
    participant Google_Home
    participant Alexa
    participant User

    Note over Scheduler: Runs every 5 minutes

    Scheduler->>Reminder_Service: Check for upcoming events needing reminders
    Reminder_Service->>Calendar_Service: Get events in next 24 hours
    Calendar_Service->>PostgreSQL: SELECT events WHERE<br/>start_time BETWEEN NOW() AND NOW()+24h<br/>AND reminder not created

    PostgreSQL-->>Calendar_Service: [{event_id, details, attendees}]
    Calendar_Service-->>Reminder_Service: Event list

    loop For each event without reminder
        Reminder_Service->>PostgreSQL: Get user preferences & context
        PostgreSQL-->>Reminder_Service: {user_prefs, work_schedule, past_behavior}

        alt Event requires travel (pickup/dropoff)
            Reminder_Service->>Location_Service: Get user's current location
            Location_Service-->>Reminder_Service: {lat, lng}

            Reminder_Service->>Traffic_API: Get travel time to event location
            Traffic_API-->>Reminder_Service: {duration_minutes, traffic_level}
        end

        Reminder_Service->>AI_Agent: Generate smart reminder
        Note over Reminder_Service,AI_Agent: Context: event, user, location, traffic, other commitments

        AI_Agent->>Redis: Check cache for similar reminder
        Redis-->>AI_Agent: Cache miss

        AI_Agent->>LLM: Generate personalized reminder
        Note over AI_Agent,LLM: Prompt: "Create actionable reminder for:<br/>Event: Piano Class 4:30 PM<br/>User: Sarah (Wife)<br/>Traffic: 15 min drive<br/>Context: Has meeting until 4:00 PM"

        LLM-->>AI_Agent: {reminder_text: "Your daughter's piano class starts at 4:30 PM.<br/>You should leave by 4:10 PM (15 min drive + traffic).<br/>Your meeting ends at 4:00 PM, so you'll have time.",<br/>remind_at: "2025-11-12T16:00:00Z",<br/>channels: ["push", "google_home"]}

        AI_Agent->>Redis: Cache reminder pattern
        Redis-->>AI_Agent: Cached

        AI_Agent-->>Reminder_Service: Reminder details

        Reminder_Service->>PostgreSQL: INSERT INTO reminders<br/>{event_id, user_id, message, remind_at, channels}
        PostgreSQL-->>Reminder_Service: {reminder_id}

        Reminder_Service->>Redis: Add to reminder_queue (sorted set by time)
        Redis-->>Reminder_Service: Queued
    end

    Note over Scheduler: Time passes...

    Scheduler->>Redis: Get due reminders from queue<br/>ZRANGEBYSCORE reminder_queue 0 {current_timestamp}
    Redis-->>Scheduler: [{reminder_id, details}]

    loop For each due reminder
        Scheduler->>Notification_Service: Send reminder
        Notification_Service->>PostgreSQL: Get reminder details
        PostgreSQL-->>Notification_Service: {user_id, message, channels}

        par Parallel Multi-Channel Delivery
            Notification_Service->>Push_Service: Send push notification
            Push_Service-->>User: Mobile push
            and
            Notification_Service->>Google_Home: Trigger announcement
            Google_Home-->>User: Voice: "Reminder: Your daughter's piano class..."
            and
            alt User has Alexa configured
                Notification_Service->>Alexa: Trigger announcement
                Alexa-->>User: Voice announcement
            end
        end

        Notification_Service->>PostgreSQL: UPDATE reminders<br/>{status: 'sent', sent_at: NOW()}
        Notification_Service->>Redis: Remove from queue
    end

    User->>Push_Service: Mark notification as read
    Push_Service->>PostgreSQL: UPDATE reminders<br/>{status: 'delivered'}
```

### Reminder Intelligence Features

1. **Context-Aware Timing**: Accounts for traffic, current location, user schedule
2. **Multi-Channel Delivery**: Push + Voice (Google Home/Alexa) simultaneously
3. **Actionable Content**: Specific instructions, not generic reminders
4. **Adaptive Lead Time**: Earlier reminder for high-traffic times
5. **Conflict Detection**: Warns if user has overlapping commitment

### Reminder Types and Lead Times

| Event Type | Default Lead Time | Adaptive Factors |
|------------|-------------------|------------------|
| Pickup/Dropoff | 15-30 min | Traffic, distance, weather |
| Online Class (Child) | 5 min | Just enough time to set up laptop |
| Work Meeting | 10 min | Standard buffer |
| Appointment | 30-60 min | Travel time dependent |
| Task Deadline | 2 hours | Estimated task duration |

---

## 4. Daily Summary Generation

### User Story
*As a user, I want a morning summary of my day and an evening summary of tomorrow, so I can plan ahead.*

### Flow Diagram

```mermaid
sequenceDiagram
    autonumber
    participant Scheduler
    participant Summary_Service
    participant Calendar_Service
    participant Task_Service
    participant AI_Agent
    participant LLM
    participant PostgreSQL
    participant Redis
    participant Notification_Service
    participant User

    Note over Scheduler: Morning: 6:00 AM<br/>Evening: 8:00 PM

    Scheduler->>Summary_Service: Trigger summary generation<br/>{type: 'morning' | 'evening'}

    loop For each user in family
        Summary_Service->>Redis: Check cache<br/>Key: daily_summary:{user_id}:{date}

        alt Cache Hit
            Redis-->>Summary_Service: Cached summary
            Summary_Service-->>Notification_Service: Use cached
        else Cache Miss
            Summary_Service->>Calendar_Service: Get events for target date
            Calendar_Service->>PostgreSQL: SELECT events WHERE<br/>start_time::date = {target_date}<br/>AND (created_by = {user_id} OR<br/>{user_id} IN attendees)
            PostgreSQL-->>Calendar_Service: Event list
            Calendar_Service-->>Summary_Service: [{events}]

            Summary_Service->>Task_Service: Get pending tasks
            Task_Service->>PostgreSQL: SELECT tasks WHERE<br/>assigned_to = {user_id}<br/>AND status IN ('pending', 'carried_forward')
            PostgreSQL-->>Task_Service: Task list
            Task_Service-->>Summary_Service: [{tasks}]

            Summary_Service->>Calendar_Service: Get recent changes
            Calendar_Service->>PostgreSQL: SELECT events WHERE<br/>updated_at > NOW() - INTERVAL '24 hours'<br/>AND {user_id} involved
            PostgreSQL-->>Calendar_Service: Changed events
            Calendar_Service-->>Summary_Service: Changes

            Summary_Service->>Summary_Service: Analyze & prioritize
            Note over Summary_Service: - Group by time blocks<br/>- Identify conflicts<br/>- Highlight urgent items<br/>- Detect pattern changes

            Summary_Service->>AI_Agent: Generate summary
            Note over Summary_Service,AI_Agent: Context: events, tasks, changes,<br/>user preferences, family context

            AI_Agent->>LLM: Create summary
            Note over AI_Agent,LLM: Prompt: "Create concise daily summary:<br/>Morning block: {events}<br/>Afternoon: {events}<br/>Tasks: {pending_tasks}<br/>Changes: {schedule_changes}<br/><br/>Make it conversational, prioritize important items."

            LLM-->>AI_Agent: {summary_text, highlights, priority_count}

            AI_Agent-->>Summary_Service: Summary content

            Summary_Service->>Redis: Cache summary (TTL: 1 hour)
            Redis-->>Summary_Service: Cached
        end

        Summary_Service->>Notification_Service: Deliver summary

        alt Morning Summary
            Notification_Service->>User: Push notification:<br/>"Good morning! Here's your day"
            Note over User: User opens app
            User->>Notification_Service: Request full summary
            Notification_Service-->>User: Detailed view with timeline
        else Evening Summary
            Notification_Service->>User: Voice on smart speaker:<br/>"Here's what's happening tomorrow..."
        end
    end

    Note over User: User can ask follow-up questions

    User->>Summary_Service: Voice: "What time is the piano class?"
    Summary_Service->>AI_Agent: Query against summary context
    AI_Agent-->>Summary_Service: "Piano class is at 4:30 PM"
    Summary_Service-->>User: Voice response
```

### Summary Structure

```json
{
  "date": "2025-11-12",
  "user_id": "user_uuid",
  "summary_text": "Good morning! You have 5 events today...",
  "time_blocks": {
    "morning": {
      "events": 2,
      "highlight": "Team meeting at 10 AM (WFH)"
    },
    "afternoon": {
      "events": 3,
      "highlight": "Pick up Sarah at 3:30 PM - leave by 3:15 PM"
    },
    "evening": {
      "events": 1,
      "highlight": "Son's piano class 4:30-5:30 PM"
    }
  },
  "pending_tasks": [
    {"title": "Laundry", "priority": "medium", "carried_forward": true}
  ],
  "changes": [
    {"type": "time_change", "event": "Piano class", "old": "4:00 PM", "new": "4:30 PM"}
  ],
  "conflicts": [],
  "priority_items": 2
}
```

---

## 5. Task Carry-Forward Flow

### User Story
*As a user, if I don't complete a task today, I want it automatically carried forward to tomorrow with increased priority.*

### Flow Diagram

```mermaid
sequenceDiagram
    autonumber
    participant Scheduler
    participant Task_Service
    participant AI_Agent
    participant LLM
    participant PostgreSQL
    participant Notification_Service
    participant User

    Note over Scheduler: End of day: 11:59 PM

    Scheduler->>Task_Service: Run daily task reconciliation
    Task_Service->>PostgreSQL: SELECT tasks WHERE<br/>due_date = TODAY<br/>AND status = 'pending'
    PostgreSQL-->>Task_Service: Uncompleted tasks list

    loop For each uncompleted task
        Task_Service->>PostgreSQL: Get task history & context
        PostgreSQL-->>Task_Service: {attempts, assigned_to, created_date}

        Task_Service->>AI_Agent: Analyze task for carry-forward
        AI_Agent->>LLM: Determine action
        Note over AI_Agent,LLM: Prompt: "Task: {task_details}<br/>Assigned to: {user}<br/>Attempts: {count}<br/>Last carried forward: {date}<br/><br/>Should this task:<br/>1. Carry forward with higher priority<br/>2. Mark as cancelled<br/>3. Reassign to another family member"

        LLM-->>AI_Agent: {action: 'carry_forward',<br/>new_priority: 'high',<br/>recommendation: 'Schedule for morning'}

        alt Carry Forward
            Task_Service->>PostgreSQL: BEGIN TRANSACTION

            Task_Service->>PostgreSQL: UPDATE tasks SET<br/>status = 'carried_forward',<br/>carry_forward_count = carry_forward_count + 1<br/>WHERE id = {task_id}

            Task_Service->>PostgreSQL: INSERT INTO task_history<br/>{task_id, action: 'carried_forward', reason}

            Task_Service->>PostgreSQL: UPDATE tasks SET<br/>due_date = TOMORROW,<br/>priority = {new_priority},<br/>status = 'pending'

            Task_Service->>PostgreSQL: COMMIT TRANSACTION

            Task_Service->>Notification_Service: Notify user of carry-forward
            Notification_Service-->>User: "Task '{title}' not completed today.<br/>Moved to tomorrow with high priority."

        else Escalate (if carried forward 3+ times)
            Task_Service->>Notification_Service: Alert family
            Notification_Service-->>User: "Task '{title}' has been pending for 3 days.<br/>Would you like to reassign or cancel?"

            User->>Task_Service: Decision (reassign/cancel/keep)
            Task_Service->>PostgreSQL: UPDATE based on decision
        end
    end

    Task_Service->>PostgreSQL: Generate daily task report
    PostgreSQL-->>Task_Service: {completed: 8, pending: 2, carried_forward: 1}

    Task_Service->>Notification_Service: Send report to family
    Notification_Service-->>User: "Daily task summary: 8 completed, 1 carried forward"
```

### Carry-Forward Logic

```python
def determine_carry_forward_action(task):
    if task.carry_forward_count >= 3:
        return {
            "action": "escalate",
            "priority": "urgent",
            "notification": "alert_family"
        }
    elif task.carry_forward_count == 2:
        return {
            "action": "carry_forward",
            "priority": "high",
            "suggestion": "Consider reassigning or breaking into smaller tasks"
        }
    else:
        return {
            "action": "carry_forward",
            "priority": "medium" if task.priority == "low" else "high",
            "suggestion": None
        }
```

---

## 6. Multi-Calendar Synchronization

### User Story
*As a user, I want my Google Calendar events automatically synced to CoupleCal, so I don't have to manually add them.*

### Flow Diagram

```mermaid
sequenceDiagram
    autonumber
    participant User
    participant Web_UI
    participant API_Gateway
    participant Integration_Service
    participant Google_Calendar_API
    participant Event_Service
    participant PostgreSQL
    participant Webhook_Handler

    Note over User: Initial Setup

    User->>Web_UI: Click "Connect Google Calendar"
    Web_UI->>API_Gateway: GET /api/integrations/google/auth
    API_Gateway->>Integration_Service: Initiate OAuth flow
    Integration_Service-->>Web_UI: Redirect to Google OAuth
    Web_UI-->>User: Google login page

    User->>Google_Calendar_API: Authorize CoupleCal
    Google_Calendar_API-->>Web_UI: Redirect with auth code
    Web_UI->>API_Gateway: POST /api/integrations/google/callback<br/>{code}

    API_Gateway->>Integration_Service: Exchange code for tokens
    Integration_Service->>Google_Calendar_API: POST /oauth/token
    Google_Calendar_API-->>Integration_Service: {access_token, refresh_token}

    Integration_Service->>PostgreSQL: INSERT INTO integrations<br/>{user_id, type: 'google_calendar',<br/>credentials: {encrypted_tokens}}
    PostgreSQL-->>Integration_Service: {integration_id}

    Integration_Service->>Google_Calendar_API: Setup webhook for calendar changes
    Google_Calendar_API-->>Integration_Service: {webhook_id}

    Integration_Service->>PostgreSQL: UPDATE integrations<br/>{webhook_id, is_active: true}

    Integration_Service-->>Web_UI: Setup complete
    Web_UI-->>User: "Google Calendar connected successfully"

    Note over Integration_Service: Initial Sync

    Integration_Service->>Google_Calendar_API: GET /calendars/{calendarId}/events<br/>?timeMin=NOW&timeMax=NOW+30days
    Google_Calendar_API-->>Integration_Service: Event list

    loop For each Google Calendar event
        Integration_Service->>Event_Service: Sync event
        Event_Service->>PostgreSQL: SELECT FROM events<br/>WHERE external_event_id = {google_event_id}

        alt Event doesn't exist
            Event_Service->>PostgreSQL: INSERT INTO events<br/>{title, start, end, source: 'google_calendar'}
        else Event exists
            Event_Service->>PostgreSQL: UPDATE events<br/>WHERE external_event_id = {google_event_id}
        end
    end

    Integration_Service->>PostgreSQL: UPDATE integrations<br/>{last_synced_at: NOW()}

    Note over Integration_Service: Real-time Updates

    Google_Calendar_API->>Webhook_Handler: POST /webhooks/google-calendar<br/>{calendar_id, change_type}

    Webhook_Handler->>Integration_Service: Process change notification
    Integration_Service->>Google_Calendar_API: GET /events/{eventId}
    Google_Calendar_API-->>Integration_Service: Updated event data

    Integration_Service->>Event_Service: Sync updated event
    Event_Service->>PostgreSQL: UPDATE events

    Event_Service->>Notification_Service: Notify user of change
    Notification_Service-->>User: "Your Google Calendar event was updated"
```

### Sync Strategy

| Sync Type | Frequency | Trigger |
|-----------|-----------|---------|
| Initial Sync | Once (on connect) | User authorizes integration |
| Full Sync | Daily (3 AM) | Scheduled job |
| Incremental Sync | Every 15 minutes | Scheduled job |
| Real-time Update | Instant | Google Calendar webhook |

---

## 7. Google Home/Alexa Reminder Delivery

### User Story
*As a parent, I want reminders announced on my Google Home, so my children hear them even if they don't check their phones.*

### Flow Diagram

```mermaid
sequenceDiagram
    autonumber
    participant Reminder_Service
    participant Notification_Service
    participant Google_Home_API
    participant Alexa_API
    participant Google_Home_Device
    participant Alexa_Device
    participant Child

    Note over Reminder_Service: Reminder is due

    Reminder_Service->>Notification_Service: Send reminder<br/>{user_id, message, channels: ["google_home", "alexa"]}

    Notification_Service->>Notification_Service: Get user's smart speaker config
    Note over Notification_Service: User preferences:<br/>- Google Home: Living room<br/>- Alexa: Kitchen

    par Parallel Delivery to Smart Speakers
        Notification_Service->>Google_Home_API: POST /broadcast
        Note over Notification_Service,Google_Home_API: {message: "It's 3:55 PM, five minutes before<br/>your piano class. Please connect to your laptop now.",<br/>device_id: "living_room_speaker"}

        Google_Home_API->>Google_Home_Device: Trigger broadcast
        Google_Home_Device->>Child: Voice announcement

        and

        Notification_Service->>Alexa_API: POST /skill/announce
        Note over Notification_Service,Alexa_API: {message: "Piano class reminder...",<br/>device_id: "kitchen_echo"}

        Alexa_API->>Alexa_Device: Trigger announcement
        Alexa_Device->>Child: Voice announcement
    end

    alt Child responds via voice
        Child->>Google_Home_Device: "Okay Google, I'm ready"
        Google_Home_Device->>Google_Home_API: Voice command
        Google_Home_API->>Notification_Service: Acknowledgment
        Notification_Service->>Reminder_Service: Mark reminder as acknowledged
    end
```

---

## 8. Authentication and Session Management

### User Story
*As a user, I want to securely log in and have my session persist across devices.*

### Flow Diagram

```mermaid
sequenceDiagram
    autonumber
    participant User
    participant Web_UI
    participant API_Gateway
    participant Auth_Service
    participant PostgreSQL
    participant Redis

    Note over User: Login Flow

    User->>Web_UI: Enter email & password
    Web_UI->>API_Gateway: POST /api/auth/login<br/>{email, password}

    API_Gateway->>Auth_Service: Authenticate
    Auth_Service->>PostgreSQL: SELECT FROM users<br/>WHERE email = {email}
    PostgreSQL-->>Auth_Service: User record

    Auth_Service->>Auth_Service: Verify password hash (bcrypt)

    alt Valid Credentials
        Auth_Service->>Auth_Service: Generate JWT tokens<br/>- Access token (15 min)<br/>- Refresh token (7 days)

        Auth_Service->>Redis: Store session<br/>Key: session:{user_id}<br/>Value: {session_data, refresh_token_hash}
        Redis-->>Auth_Service: Stored (TTL: 7 days)

        Auth_Service->>PostgreSQL: INSERT INTO audit_log<br/>{user_id, action: 'login', ip, user_agent}

        Auth_Service-->>API_Gateway: {access_token, refresh_token}
        API_Gateway-->>Web_UI: Tokens + user data
        Web_UI->>Web_UI: Store tokens (httpOnly cookies)
        Web_UI-->>User: Redirect to dashboard

    else Invalid Credentials
        Auth_Service-->>API_Gateway: 401 Unauthorized
        API_Gateway-->>Web_UI: Error
        Web_UI-->>User: "Invalid email or password"
    end

    Note over User: Accessing Protected Resources

    User->>Web_UI: Click "View Calendar"
    Web_UI->>API_Gateway: GET /api/events<br/>Authorization: Bearer {access_token}

    API_Gateway->>Auth_Service: Verify access token
    Auth_Service->>Auth_Service: Verify JWT signature & expiry

    alt Valid Token
        Auth_Service-->>API_Gateway: {user_id, permissions}
        API_Gateway->>Event_Service: Forward request with user context
        Event_Service-->>API_Gateway: Event data
        API_Gateway-->>Web_UI: Response
        Web_UI-->>User: Display calendar

    else Expired Token
        Auth_Service-->>API_Gateway: 401 Token Expired
        API_Gateway-->>Web_UI: Token expired

        Note over Web_UI: Automatic Token Refresh

        Web_UI->>API_Gateway: POST /api/auth/refresh<br/>{refresh_token}
        API_Gateway->>Auth_Service: Validate refresh token
        Auth_Service->>Redis: GET session:{user_id}
        Redis-->>Auth_Service: Session data

        Auth_Service->>Auth_Service: Verify refresh token hash

        alt Valid Refresh Token
            Auth_Service->>Auth_Service: Generate new access token
            Auth_Service-->>API_Gateway: {new_access_token}
            API_Gateway-->>Web_UI: New token
            Web_UI->>Web_UI: Update stored token
            Web_UI->>API_Gateway: Retry original request with new token
        else Invalid Refresh Token
            Auth_Service-->>API_Gateway: 401 Unauthorized
            API_Gateway-->>Web_UI: Session expired
            Web_UI-->>User: Redirect to login
        end
    end

    Note over User: Logout

    User->>Web_UI: Click "Logout"
    Web_UI->>API_Gateway: POST /api/auth/logout
    API_Gateway->>Auth_Service: Invalidate session
    Auth_Service->>Redis: DELETE session:{user_id}
    Auth_Service->>PostgreSQL: INSERT INTO audit_log<br/>{user_id, action: 'logout'}
    Auth_Service-->>API_Gateway: Success
    API_Gateway-->>Web_UI: Logged out
    Web_UI->>Web_UI: Clear tokens
    Web_UI-->>User: Redirect to login
```

### JWT Token Structure

```json
{
  "access_token": {
    "sub": "user_uuid",
    "email": "user@example.com",
    "family_id": "family_uuid",
    "role": "wife",
    "iat": 1699632000,
    "exp": 1699632900
  },
  "refresh_token": {
    "sub": "user_uuid",
    "type": "refresh",
    "iat": 1699632000,
    "exp": 1700236800
  }
}
```

---

## Conclusion

These sequence diagrams demonstrate:

1. **End-to-end flow** of key features
2. **Component interactions** and data flow
3. **Error handling** and fallback mechanisms
4. **Performance optimizations** (caching, async processing)
5. **Security measures** (authentication, encryption)

Each flow is designed for:
- **Reliability**: Multiple fallbacks and error handling
- **Performance**: Caching and async processing
- **User Experience**: Clear feedback and intelligent defaults
- **Scalability**: Decoupled services and queuing
