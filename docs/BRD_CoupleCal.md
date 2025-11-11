# CoupleCal: Business Requirements Document (BRD)

**Document Version:** 1.0
**Date:** November 10, 2025
**Status:** Approved
**Project:** CoupleCal - AI-First Family Scheduling and Task Management Platform

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Project Overview](#2-project-overview)
3. [Business Objectives](#3-business-objectives)
4. [Scope](#4-scope)
5. [Stakeholders](#5-stakeholders)
6. [Functional Requirements](#6-functional-requirements)
7. [Non-Functional Requirements](#7-non-functional-requirements)
8. [User Stories and Use Cases](#8-user-stories-and-use-cases)
9. [System Architecture Overview](#9-system-architecture-overview)
10. [Technology Stack](#10-technology-stack)
11. [Data Requirements](#11-data-requirements)
12. [Integration Requirements](#12-integration-requirements)
13. [Security Requirements](#13-security-requirements)
14. [Success Metrics and KPIs](#14-success-metrics-and-kpis)
15. [Risks and Assumptions](#15-risks-and-assumptions)
16. [Timeline and Milestones](#16-timeline-and-milestones)
17. [Appendix](#17-appendix)

---

## 1. Executive Summary

### 1.1 Purpose

CoupleCal is an AI-first, production-grade scheduling and task management system designed specifically for busy couples with children. The platform addresses the critical challenge of managing complex family schedules involving multiple calendars, pickups, drop-offs, classes, and household tasks through intelligent automation and voice-first interaction.

### 1.2 Business Problem

Modern families face significant challenges in coordinating schedules:
- Multiple calendars (work, school, personal) require manual consolidation
- Time-sensitive commitments (pickups, appointments) are often missed
- Task delegation and accountability are unclear
- Manual entry of calendar events is time-consuming and error-prone
- Existing solutions lack intelligence and require constant manual management

### 1.3 Proposed Solution

CoupleCal leverages cutting-edge AI and multi-agent systems to provide:
- **Image-to-Calendar AI**: Photograph any calendar and automatically extract events
- **Voice-First Interface**: Complete hands-free operation for busy parents
- **Smart Reminders**: Context-aware, actionable notifications with traffic considerations
- **Intelligent Task Management**: Automatic task carry-forward with accountability tracking
- **Multi-Calendar Sync**: Unified view of all family commitments
- **Zero-Failure Operation**: 99.99% uptime through multi-provider AI fallback

### 1.4 Key Differentiators

1. **Image-to-Calendar Extraction**: Proprietary OCR + Vision LLM pipeline (unique feature)
2. **Voice-Native Design**: Built for hands-free operation while driving or multitasking
3. **Multi-Agent AI**: Specialized AI agents for different tasks with intelligent fallback
4. **Context-Aware Intelligence**: Reminders consider location, traffic, schedule conflicts
5. **Zero-Failure Guarantee**: 4-tier LLM fallback ensures system always works

### 1.5 Expected Outcomes

- **Time Savings**: 5-10 hours per family per month
- **Missed Events**: Reduce to near-zero through intelligent reminders
- **User Satisfaction**: 4.5+ star rating target
- **Market Position**: Category leader in AI-powered family scheduling
- **Revenue**: Profitable at 500+ families ($10-20/month subscription)

---

## 2. Project Overview

### 2.1 Project Background

CoupleCal was conceived to solve the real-world problem faced by dual-income families managing children's activities, work schedules, and household responsibilities. Traditional calendar apps fail because they:
- Don't understand context (who needs to pick up whom)
- Require manual data entry (time-consuming)
- Lack intelligent reminders (generic notifications)
- Don't handle task accountability
- Can't integrate non-digital calendars (school wall calendars)

### 2.2 Project Vision

To become the definitive AI-powered family coordination platform that makes managing complex family schedules effortless through intelligent automation, voice interaction, and zero-failure reliability.

### 2.3 Project Mission

Deliver a production-grade, scalable family scheduling platform that:
- Saves families 5-10 hours per month
- Eliminates missed pickups and appointments
- Provides intelligent, actionable reminders
- Works seamlessly across devices and voice assistants
- Scales from 100 to 100,000 families without rewrites

### 2.4 Target Market

**Primary Market:**
- Dual-income families with children (ages 5-15)
- 2-4 family members
- Located in urban/suburban areas
- Technology-savvy, willing to pay for time-saving solutions
- Annual household income: $75,000+

**Market Size:**
- United States: 24 million families with children
- Target Addressable Market (TAM): 10 million families
- Serviceable Addressable Market (SAM): 1 million families (willing to pay)
- Serviceable Obtainable Market (SOM): 100,000 families (Year 3 goal)

**Geographic Focus:**
- Phase 1: United States (English)
- Phase 2: Canada, UK, Australia (English-speaking)
- Phase 3: International expansion (multi-language)

---

## 3. Business Objectives

### 3.1 Primary Objectives

1. **Product Launch**
   - Deliver MVP within 4 months
   - Achieve 100 beta families in first 6 months
   - Reach 1,000 paying families by end of Year 1

2. **Revenue Goals**
   - Break-even at 500 families (6-9 months)
   - $120,000 ARR (Annual Recurring Revenue) by end of Year 1
   - $1.2M ARR by end of Year 2
   - $10M ARR by end of Year 3

3. **Product Excellence**
   - Maintain 99.9% uptime SLA
   - Achieve 4.5+ star rating on app stores
   - Sub-2 second response time for 95% of requests
   - 90%+ accuracy for image-to-calendar extraction

4. **Market Position**
   - Become #1 AI-powered family calendar within 18 months
   - Secure media coverage in TechCrunch, Product Hunt, parenting blogs
   - Build community of 10,000+ users by end of Year 2

### 3.2 Secondary Objectives

1. **Technology Innovation**
   - Patent image-to-calendar AI pipeline
   - Publish research on multi-agent family scheduling
   - Open-source non-competitive components

2. **Strategic Partnerships**
   - Integration with major calendar providers (Google, Microsoft, Apple)
   - Partnership with smart speaker platforms (Alexa, Google Home)
   - School district partnerships for automatic calendar sync

3. **Team Building**
   - Hire 5-person core team (2 engineers, 1 designer, 1 product, 1 marketing)
   - Build advisory board with family tech experts
   - Establish company culture and values

---

## 4. Scope

### 4.1 In-Scope

**Phase 1: MVP (Months 1-4)**
- User authentication and family management
- Manual event creation (web UI)
- Voice command event creation
- Image-to-calendar extraction (core feature)
- Smart reminder generation and delivery
- Google Calendar integration
- Task management with carry-forward logic
- Daily summary generation
- Push notifications and email
- Basic analytics dashboard

**Phase 2: Enhanced Features (Months 5-8)**
- Alexa Skills integration
- Google Home Actions integration
- Microsoft Outlook calendar sync
- Advanced voice commands (update, delete, query)
- Conflict detection and resolution
- Multi-calendar consolidation
- Mobile app (iOS and Android)
- Improved image-to-calendar accuracy (fine-tuning)
- Family insights and analytics

**Phase 3: Advanced Features (Months 9-12)**
- Predictive scheduling (AI suggests optimal times)
- Shared family notes and shopping lists
- Location-based reminders
- Car integration (Apple CarPlay, Android Auto)
- Smart home integration (door locks, lights)
- Family communication hub
- Advanced task dependencies
- Budget tracking integration

### 4.2 Out-of-Scope

**Explicitly Excluded:**
- Social networking features (not a social platform)
- Video calling or messaging (use existing tools)
- Document storage (not a file manager)
- Photo sharing (not a photo app)
- Financial management (limited to budget tracking)
- Health tracking (not a fitness app)
- Educational content delivery (not a learning platform)

**Future Consideration:**
- Enterprise/business use cases
- Multi-family communities (neighborhoods)
- Pet care scheduling
- Meal planning and grocery integration
- House maintenance tracking

---

## 5. Stakeholders

### 5.1 Internal Stakeholders

| Role | Name/Title | Responsibilities | Influence |
|------|------------|------------------|-----------|
| **Product Owner** | TBD | Product vision, roadmap, prioritization | High |
| **Technical Lead** | TBD | Architecture, technical decisions, code quality | High |
| **Engineering Team** | 2-3 Engineers | Development, testing, deployment | High |
| **UI/UX Designer** | TBD | User experience, visual design, prototyping | Medium |
| **QA Lead** | TBD | Quality assurance, testing strategy | Medium |
| **DevOps Engineer** | TBD | Infrastructure, deployment, monitoring | Medium |
| **Marketing Lead** | TBD | Go-to-market, user acquisition, branding | High |
| **Customer Success** | TBD | User onboarding, support, retention | Medium |

### 5.2 External Stakeholders

| Stakeholder | Interest | Influence |
|-------------|----------|-----------|
| **End Users (Parents)** | Simplified scheduling, time savings | High |
| **Children (Indirect)** | Reliable pickups, clear schedules | Medium |
| **Investors** | ROI, growth metrics, market traction | High |
| **Technology Partners** | API usage, partnership terms | Medium |
| **Regulatory Bodies** | Data privacy, COPPA compliance | Medium |
| **Competitors** | Market positioning, feature parity | Low |

### 5.3 User Personas

**Persona 1: Working Mom Sarah**
- **Age:** 35
- **Occupation:** Marketing Manager
- **Family:** Husband (also working), 2 kids (ages 7 and 10)
- **Pain Points:** Juggling work meetings, school pickups, extracurricular activities
- **Goals:** Never miss a pickup, reduce mental load, share responsibilities with husband
- **Tech Savviness:** High
- **Willingness to Pay:** $15-20/month

**Persona 2: Working Dad Michael**
- **Age:** 38
- **Occupation:** Software Engineer
- **Family:** Wife (part-time), 3 kids (ages 5, 8, 12)
- **Pain Points:** Forgets tasks, unclear on who's responsible for what
- **Goals:** Clear task assignments, automated reminders, visibility into family schedule
- **Tech Savviness:** Very High
- **Willingness to Pay:** $20/month

**Persona 3: Stay-at-Home Parent Jennifer**
- **Age:** 32
- **Occupation:** Stay-at-home mom
- **Family:** Husband (working), 2 kids (ages 4 and 6)
- **Pain Points:** Managing all logistics alone, husband unaware of schedule
- **Goals:** Share visibility with husband, automate routine reminders, reduce stress
- **Tech Savviness:** Medium
- **Willingness to Pay:** $10-15/month

---

## 6. Functional Requirements

### 6.1 User Management (Priority: CRITICAL)

**FR-001: User Registration**
- System shall allow new users to register with email and password
- System shall validate email format and password strength (min 8 characters, 1 uppercase, 1 number)
- System shall send email verification within 5 minutes
- System shall support OAuth 2.0 (Google, Apple, Microsoft)

**FR-002: User Authentication**
- System shall authenticate users via JWT (JSON Web Tokens)
- Access tokens shall expire in 15 minutes
- Refresh tokens shall expire in 7 days
- System shall support logout and token revocation

**FR-003: Family Management**
- Users shall create or join a family group
- Families shall support 2-10 members
- Each user shall have a role (Husband, Wife, Child, Caregiver)
- Family admin shall manage member permissions

**FR-004: User Profile**
- Users shall update profile (name, email, phone, preferences)
- Users shall set notification preferences (push, email, voice, SMS)
- Users shall configure default reminder lead times
- Users shall link external calendar accounts

### 6.2 Event Management (Priority: CRITICAL)

**FR-005: Event Creation**
- Users shall create events with: title, description, start time, end time, type, location
- System shall support event types: Work, Class, Pickup, Dropoff, Appointment, Personal, Family
- Users shall assign attendees from family members
- Users shall set event recurrence (daily, weekly, monthly, custom)

**FR-006: Event Editing and Deletion**
- Users shall edit existing events (with confirmation if attendees affected)
- Users shall delete events (move to trash for 30 days)
- System shall track event history (who created, last modified)
- System shall support bulk operations (delete multiple, reschedule)

**FR-007: Event Views**
- Users shall view events in: Day, Week, Month, Agenda views
- System shall filter events by: Type, Attendee, Calendar Source
- Users shall search events by: Title, Location, Description
- System shall highlight conflicts (overlapping events for same user)

**FR-008: Event Sources**
- System shall track event source: Manual, Voice, Image Extraction, Google Calendar, Recurring
- Events shall link back to original source (e.g., calendar image)
- System shall maintain metadata (confidence scores for AI-extracted events)

### 6.3 Voice Interface (Priority: HIGH)

**FR-009: Voice Command Processing**
- System shall support voice commands via web browser (Web Speech API)
- System shall transcribe audio to text using Whisper API (95%+ accuracy)
- System shall process commands in <5 seconds (end-to-end)
- System shall support following intents:
  - Add calendar event
  - Add task/reminder
  - Query schedule ("What's on my calendar tomorrow?")
  - Update event (reschedule, change details)
  - Mark task complete

**FR-010: Voice Command Disambiguation**
- System shall detect ambiguous commands (missing date, time, assignee)
- System shall prompt user for clarification via voice response
- System shall use context to infer missing information (e.g., "tomorrow" means next day)
- System shall confirm actions via text-to-speech

**FR-011: Full Voice Mode**
- Users shall activate "Full Voice Mode" for hands-free operation
- System shall listen continuously with wake word detection (optional)
- System shall provide voice feedback for all actions
- System shall work while driving (no screen interaction required)

### 6.4 Image-to-Calendar Extraction (Priority: CRITICAL - KEY DIFFERENTIATOR)

**FR-012: Calendar Image Upload**
- Users shall upload calendar images via: Camera, Photo Library, Drag-and-Drop
- System shall support formats: JPG, PNG, HEIC, PDF
- System shall accept images up to 10MB
- System shall preprocess images (deskew, denoise, enhance contrast)

**FR-013: OCR and Event Extraction**
- System shall perform OCR using Tesseract and/or Azure Computer Vision
- System shall extract events using GPT-4 Vision (primary) or Claude Vision (fallback)
- System shall identify for each event: Title, Date, Start Time, End Time, Location, Attendees
- System shall achieve 90%+ accuracy for well-lit, clear images

**FR-014: Event Validation and Review**
- System shall assign confidence score (0-1) to each extracted event
- Events with confidence <0.8 shall require manual review
- Users shall review extracted events before adding to calendar
- Users shall edit, confirm, or reject each extracted event
- System shall notify user when processing completes (15-30 seconds)

**FR-015: Learning and Improvement**
- System shall log user corrections for fine-tuning
- System shall detect patterns (recurring class names, locations)
- System shall improve accuracy over time with user feedback

### 6.5 Task Management (Priority: HIGH)

**FR-016: Task Creation**
- Users shall create tasks with: Title, Description, Assignee, Due Date, Priority
- System shall support priority levels: Low, Medium, High, Urgent
- Tasks shall link to events (e.g., "Buy birthday gift" for "Birthday Party" event)
- Users shall set task dependencies (Task B requires Task A completion)

**FR-017: Task Carry-Forward**
- System shall automatically carry forward uncompleted tasks to next day at 11:59 PM
- Carried-forward tasks shall increase in priority
- System shall track carry-forward count
- Tasks carried forward 3+ times shall escalate (notify all family members)

**FR-018: Task Completion**
- Users shall mark tasks complete with single tap/voice command
- System shall log who completed task and when
- System shall calculate completion rate per user
- Completed tasks shall remain visible for 30 days

**FR-019: Task Accountability**
- System shall show accountability metrics (tasks completed on time vs late)
- Users shall view "who failed to complete what" report
- System shall send gentle reminders to assignee before due date
- Family shall view overall task completion dashboard

### 6.6 Smart Reminders (Priority: CRITICAL)

**FR-020: Reminder Generation**
- System shall automatically generate reminders for all events
- Reminders shall be context-aware (consider traffic, location, user schedule)
- System shall use AI to create actionable reminder text (not generic)
- Reminder lead time shall adapt based on:
  - Event type (Pickup: 15-30 min, Online Class: 5 min, Work Meeting: 10 min)
  - Real-time traffic (longer lead time if heavy traffic)
  - User location (start navigation alert)
  - User's other commitments (conflict warning)

**FR-021: Reminder Delivery**
- System shall deliver reminders via multiple channels simultaneously:
  - Push notifications (mobile, web)
  - Email (if configured)
  - Voice (Google Home, Alexa)
  - SMS (optional, paid feature)
- Users shall acknowledge reminders (mark as "seen")
- System shall escalate unacknowledged critical reminders (re-notify after 5 min)

**FR-022: Reminder Customization**
- Users shall set default lead times per event type
- Users shall disable reminders for specific events
- Users shall snooze reminders (5, 10, 15, 30 minutes)
- Users shall configure quiet hours (no reminders 10 PM - 7 AM)

### 6.7 Daily Summaries (Priority: MEDIUM)

**FR-023: Morning Summary**
- System shall generate morning summary at 6:00 AM (user-configurable)
- Summary shall include:
  - Today's events grouped by time block (morning, afternoon, evening)
  - Pending tasks assigned to user
  - Schedule changes from previous day
  - Conflicts or important alerts
- Summary shall be delivered via: Push notification, Email, Voice (smart speaker)

**FR-024: Evening Preview**
- System shall generate next-day preview at 8:00 PM (user-configurable)
- Preview shall include tomorrow's schedule and preparation items
- System shall highlight items needing preparation (e.g., "Pack soccer gear for tomorrow")

**FR-025: On-Demand Summary**
- Users shall request summary anytime via voice ("What's on my calendar today?")
- System shall respond with conversational summary
- Users shall ask follow-up questions ("What time is the piano class?")

### 6.8 Calendar Integration (Priority: HIGH)

**FR-026: Google Calendar Sync**
- Users shall connect Google Calendar via OAuth 2.0
- System shall support bidirectional sync (CoupleCal ↔ Google Calendar)
- System shall sync every 15 minutes (configurable)
- Users shall select which Google calendars to sync
- System shall handle conflicts (user chooses sync direction)

**FR-027: Microsoft Outlook Sync (Phase 2)**
- Users shall connect Microsoft 365/Outlook calendar
- System shall support bidirectional sync
- Implementation same as Google Calendar

**FR-028: Apple Calendar Sync (Phase 3)**
- Users shall connect iCloud calendar
- System shall support bidirectional sync

**FR-029: Sync Conflict Resolution**
- System shall detect sync conflicts (event modified in both systems)
- System shall notify user and present both versions
- User shall choose: Keep CoupleCal version, Keep External version, Merge

### 6.9 Smart Speaker Integration (Priority: HIGH)

**FR-030: Alexa Skills**
- Users shall enable CoupleCal Alexa Skill
- Alexa shall announce reminders via voice
- Users shall ask Alexa: "What's on my calendar today?"
- Users shall create events via Alexa: "Tell CoupleCal to add soccer practice at 4 PM"

**FR-031: Google Home Actions**
- Users shall link CoupleCal to Google Home
- Google Home shall announce reminders
- Users shall query schedule via Google Assistant
- Users shall create events via voice commands

**FR-032: Multi-Device Coordination**
- Reminders shall announce on all configured devices
- System shall avoid duplicate announcements (if user has multiple devices)
- Users shall configure which devices for which reminder types

### 6.10 Mobile App (Priority: MEDIUM - Phase 2)

**FR-033: iOS App**
- System shall provide native iOS app (React Native)
- App shall support all features from web app
- App shall integrate with iOS calendar (optional)
- App shall support iOS widgets (today's events, pending tasks)

**FR-034: Android App**
- System shall provide native Android app (React Native)
- App shall support all features from web app
- App shall integrate with Android calendar (optional)
- App shall support Android widgets

**FR-035: Mobile Notifications**
- Apps shall receive push notifications via Firebase Cloud Messaging
- Notifications shall support actions (Mark Complete, Snooze, Dismiss)
- Users shall tap notification to open relevant event/task

### 6.11 Analytics and Insights (Priority: LOW - Phase 3)

**FR-036: Family Dashboard**
- Users shall view family activity dashboard:
  - Events per week/month
  - Tasks completed vs pending
  - Busiest days/times
  - Most common event types
- Dashboard shall provide insights ("You have 20% more pickups on Tuesdays")

**FR-037: Personal Metrics**
- Users shall view personal performance:
  - Task completion rate
  - On-time vs late completions
  - Carry-forward frequency
  - Productivity trends

---

## 7. Non-Functional Requirements

### 7.1 Performance Requirements

**NFR-001: Response Time**
- Web UI page load: <2 seconds (95th percentile)
- API response time: <500ms (95th percentile)
- Voice command processing: <5 seconds (end-to-end)
- Image processing: 15-30 seconds per image
- Database query: <100ms (95th percentile)

**NFR-002: Throughput**
- System shall support 10,000 concurrent users
- System shall handle 100 requests/second per service
- Database shall handle 1,000 queries/second
- Redis shall handle 10,000 operations/second

**NFR-003: Scalability**
- System shall scale horizontally (add more instances)
- Services shall auto-scale based on CPU (70%) and memory (80%) thresholds
- System shall support 100 families in Phase 1, scale to 100,000 in Phase 3
- Database shall support read replicas for read-heavy operations

### 7.2 Reliability and Availability

**NFR-004: Uptime**
- System shall maintain 99.9% uptime (downtime <8.76 hours/year)
- Planned maintenance shall occur during low-traffic hours (2-4 AM EST)
- System shall provide advance notice (48 hours) for maintenance

**NFR-005: Fault Tolerance**
- System shall use multi-AZ deployment (AWS Availability Zones)
- Database shall have automatic failover (RDS Multi-AZ)
- Redis shall use cluster mode with replication
- LLM providers shall have 4-tier fallback (GPT-4 → Claude → Gemini → Local)

**NFR-006: Disaster Recovery**
- Database backups shall run daily (retained for 7 days)
- Point-in-time recovery shall be available (last 7 days)
- System shall restore from backup within 4 hours (RTO)
- Data loss shall be <1 hour (RPO)

### 7.3 Security Requirements

**NFR-007: Authentication and Authorization**
- System shall use industry-standard JWT authentication
- Passwords shall be hashed using bcrypt (cost factor 12)
- System shall enforce strong password policy
- System shall support multi-factor authentication (MFA) for high-security users

**NFR-008: Data Encryption**
- Data at rest shall be encrypted (AES-256)
- Data in transit shall use TLS 1.3
- Sensitive fields (credentials) shall be encrypted at application level
- Database connections shall use SSL/TLS

**NFR-009: API Security**
- APIs shall use rate limiting (100 requests/minute per user)
- System shall implement CORS policies
- System shall use security headers (helmet middleware)
- APIs shall validate all inputs (prevent SQL injection, XSS)

**NFR-010: Privacy and Compliance**
- System shall comply with GDPR (Europe)
- System shall comply with CCPA (California)
- System shall comply with COPPA (children's data)
- Users shall export all their data (data portability)
- Users shall request data deletion (right to be forgotten)

### 7.4 Usability Requirements

**NFR-011: User Experience**
- UI shall be intuitive (new user onboarding in <5 minutes)
- UI shall be responsive (mobile, tablet, desktop)
- UI shall support accessibility (WCAG 2.1 Level AA)
- UI shall provide keyboard navigation

**NFR-012: Voice Interface**
- Voice commands shall work in noisy environments (background noise filtering)
- System shall support natural language (no rigid command syntax)
- System shall provide clear voice feedback
- Voice accuracy shall be 95%+ for clear speech

**NFR-013: Error Handling**
- System shall provide user-friendly error messages
- Critical errors shall be logged with trace IDs
- Users shall have option to report bugs in-app
- System shall gracefully degrade (if AI fails, show manual entry option)

### 7.5 Maintainability and Supportability

**NFR-014: Code Quality**
- Code shall follow language-specific best practices (PEP 8 for Python, ESLint for JS)
- Code coverage shall be >80%
- All code shall be reviewed before merging (pull request approval required)
- Documentation shall be maintained for all APIs (OpenAPI/Swagger)

**NFR-015: Monitoring and Logging**
- System shall log all errors with stack traces
- System shall track key metrics (response time, error rate, active users)
- System shall provide real-time dashboards (CloudWatch, Prometheus)
- System shall alert on-call engineer for critical issues (PagerDuty)

**NFR-016: Deployability**
- System shall support zero-downtime deployments (Blue/Green)
- Deployments shall be automated via CI/CD (GitHub Actions)
- Rollback shall be possible within 5 minutes
- Database migrations shall be reversible

### 7.6 AI/ML Performance

**NFR-017: AI Accuracy**
- Image-to-calendar extraction: 90%+ accuracy for clear images
- Voice command intent classification: 95%+ accuracy
- Reminder generation quality: 4+ star rating from users
- LLM fallback success rate: 99.99% (at least one provider succeeds)

**NFR-018: AI Cost Optimization**
- LLM caching shall reduce API costs by 40-60%
- System shall use right-sized models (GPT-4 for complex, GPT-3.5 for simple)
- Voice transcription cost: <$2/month per family
- Total AI cost: <$10/month per family

**NFR-019: AI Latency**
- LLM response time: <3 seconds (primary provider)
- Fallback time: <10 seconds (all 4 tiers)
- Image processing: 15-30 seconds (acceptable for async operation)

---

## 8. User Stories and Use Cases

### 8.1 User Stories

**Epic 1: Voice-First Scheduling**

**US-001: Quick Event Creation While Driving**
- **As a** working parent driving
- **I want to** create calendar events by voice
- **So that** I don't have to stop and type while driving
- **Acceptance Criteria:**
  - User can activate voice mode with single tap
  - User can say: "Book a calendar for 4:30 to 6:30 for daughter's birthday party"
  - System confirms event details via voice
  - Event appears in calendar within 5 seconds

**US-002: Ask About Schedule**
- **As a** busy parent
- **I want to** ask "What's on my calendar tomorrow?"
- **So that** I can plan my day without opening the app
- **Acceptance Criteria:**
  - User can ask via voice or smart speaker
  - System responds with conversational summary
  - User can ask follow-up questions

**Epic 2: Image-to-Calendar Magic**

**US-003: Photograph School Calendar**
- **As a** parent with school-provided paper calendar
- **I want to** photograph the calendar and have events automatically extracted
- **So that** I don't spend 30 minutes manually entering events
- **Acceptance Criteria:**
  - User uploads photo from phone camera or library
  - System extracts events within 30 seconds
  - Accuracy is 90%+ for clear, well-lit photos
  - User can review and edit before confirming

**US-004: Photograph Work Calendar**
- **As a** professional with office wall calendar (can't share externally)
- **I want to** photograph my office calendar to sync with family
- **So that** my spouse knows when I'm unavailable
- **Acceptance Criteria:**
  - System handles various calendar formats (monthly, weekly)
  - System distinguishes between work events and personal notes
  - Events are categorized as "Work" automatically

**Epic 3: Intelligent Reminders**

**US-005: Smart Pickup Reminder**
- **As a** working parent
- **I want to** receive pickup reminders that account for traffic
- **So that** I never arrive late to pick up my child
- **Acceptance Criteria:**
  - Reminder considers real-time traffic
  - Alert time adjusts based on traffic (e.g., "Leave now, 20 min drive due to traffic")
  - Reminder is actionable ("Pick up Sarah from soccer at 5:30 PM at Lincoln Field")
  - Reminder sent via push and smart speaker

**US-006: Context-Aware Class Reminder**
- **As a** parent with child taking online classes
- **I want to** receive reminders 5 minutes before class
- **So that** my child has time to set up laptop and join
- **Acceptance Criteria:**
  - Reminder sent 5 minutes before online classes
  - Reminder includes meeting link (if available)
  - Different lead time for in-person classes (15-30 minutes)

**Epic 4: Task Management**

**US-007: Automatic Task Carry-Forward**
- **As a** family member assigned a task
- **I want to** uncompleted tasks automatically moved to tomorrow
- **So that** I don't forget pending tasks
- **Acceptance Criteria:**
  - Uncompleted tasks carry forward at end of day (11:59 PM)
  - Carried-forward tasks increase in priority
  - System notifies me in morning summary
  - Tasks carried forward 3+ times escalate to family alert

**US-008: Task Accountability**
- **As a** family admin
- **I want to** see who completed tasks on time vs late
- **So that** I can address accountability issues
- **Acceptance Criteria:**
  - Dashboard shows completion rate per family member
  - Can view "who failed to complete what" report
  - System provides gentle nudges to assignees

**Epic 5: Multi-Calendar Consolidation**

**US-009: Sync Google Calendar**
- **As a** Google Calendar power user
- **I want to** sync my work calendar with CoupleCal
- **So that** family sees when I'm busy
- **Acceptance Criteria:**
  - One-click OAuth connection to Google Calendar
  - Bidirectional sync (changes in either system reflected)
  - Can choose which Google calendars to sync
  - Sync frequency: every 15 minutes

**US-010: Unified Family View**
- **As a** family member
- **I want to** see all family calendars in one view
- **So that** I can identify conflicts and gaps
- **Acceptance Criteria:**
  - Calendar shows events from all family members
  - Can filter by: person, event type, calendar source
  - Conflicts (overlapping events for same person) are highlighted
  - Can switch between day, week, month views

### 8.2 Use Cases

**UC-001: Voice Command to Create Event**

**Actors:** User (Primary), AI Voice Agent (System), Calendar Service (System)

**Preconditions:**
- User is logged in
- User has microphone access enabled

**Main Flow:**
1. User taps "Full Voice Mode" button
2. System activates microphone and displays "Listening..."
3. User says: "Book a calendar for 4:30 to 6:30 for Person A birthday party"
4. System transcribes audio using Whisper API
5. System sends transcript to AI Agent for intent parsing
6. AI Agent identifies intent: ADD_CALENDAR_EVENT
7. AI Agent extracts entities: {title: "Person A birthday party", start: "16:30", end: "18:30"}
8. System creates event in database
9. System generates confirmation: "Event created for today 4:30 to 6:30 PM - Person A birthday party"
10. System speaks confirmation via TTS
11. User sees event in calendar UI

**Alternative Flows:**
- **3a. Ambiguous command (no date specified):**
  - System asks: "Which day did you mean?"
  - User responds: "Tomorrow"
  - System continues from step 4 with additional context

- **5a. AI primary LLM (GPT-4) fails:**
  - System tries fallback LLM (Claude)
  - If success, continues from step 6
  - If all LLMs fail, displays error with manual entry option

**Postconditions:**
- Event created in database
- Reminder scheduled
- Calendar UI updated
- Audit log created

---

**UC-002: Upload Calendar Image for Extraction**

**Actors:** User (Primary), Image Service (System), OCR Agent (System), Calendar Service (System)

**Preconditions:**
- User is logged in
- User has calendar photo ready

**Main Flow:**
1. User navigates to "Upload Calendar Photo" page
2. User selects image from camera or library
3. System uploads image to S3
4. System creates calendar_image record with status "uploaded"
5. System displays "Processing... this may take 30 seconds"
6. System preprocesses image (deskew, denoise, enhance contrast)
7. System runs OCR (Tesseract) to extract text blocks
8. System sends image + OCR text to GPT-4 Vision API
9. GPT-4 Vision returns structured JSON with extracted events
10. System validates events (date/time format, overlaps)
11. System assigns confidence scores to each event
12. System updates calendar_image record with status "completed"
13. System notifies user: "Successfully extracted 7 events"
14. User views extracted events in review UI
15. User edits/confirms each event
16. User clicks "Add to Calendar"
17. System creates events in database
18. Calendar UI updates with new events

**Alternative Flows:**
- **9a. Low confidence events (<0.8):**
  - System flags events for manual review
  - User can edit or reject flagged events

- **9b. GPT-4 Vision API fails:**
  - System tries Claude Vision API (fallback)
  - If success, continues from step 10

- **9c. All vision APIs fail:**
  - System marks calendar_image as "manual_review"
  - User receives notification to manually enter events

**Postconditions:**
- Events added to calendar
- Calendar image stored with extracted data
- User feedback logged for model improvement

---

**UC-003: Receive Smart Pickup Reminder**

**Actors:** Scheduler (System), Reminder Service (System), AI Agent (System), Notification Service (System), User (Primary)

**Preconditions:**
- User has event: "Pick up Sarah from soccer at 5:30 PM"
- User has location services enabled
- Event reminder is not yet sent

**Main Flow:**
1. Scheduler checks for events needing reminders (runs every 5 minutes)
2. Scheduler identifies pickup event at 5:30 PM
3. Reminder Service retrieves user's current location (via last known location)
4. Reminder Service queries Traffic API for travel time to event location
5. Traffic API returns: 20 minutes drive time (heavy traffic)
6. Reminder Service sends data to AI Agent:
   - Event details (pickup at 5:30 PM)
   - User location (home)
   - Travel time (20 min)
   - Current time (5:00 PM)
   - Other commitments (user in meeting until 5:00 PM)
7. AI Agent generates reminder text using LLM:
   - "Your daughter's soccer practice ends at 5:30 PM at Lincoln Field. You should leave by 5:10 PM (20 min drive due to heavy traffic). Your meeting ends at 5:00 PM, so you'll have time."
8. AI Agent sets reminder time: 5:05 PM (5 min buffer)
9. Reminder Service creates reminder in database
10. At 5:05 PM, Notification Service triggers delivery
11. Push notification sent to user's phone
12. Google Home announces reminder in living room
13. User acknowledges notification
14. System marks reminder as "delivered"

**Alternative Flows:**
- **13a. User doesn't acknowledge after 5 minutes:**
  - System sends escalated reminder (phone call or SMS)

- **4a. Traffic API unavailable:**
  - System uses default 15-minute buffer

- **7a. LLM API fails:**
  - System generates basic reminder without AI enhancement

**Postconditions:**
- Reminder delivered successfully
- User acknowledged (or escalated)
- Analytics logged (delivery success, user engagement)

---

## 9. System Architecture Overview

### 9.1 High-Level Architecture

CoupleCal is built on a **microservices architecture** using Python (FastAPI) for backend services, with a modern web frontend (Next.js/React) and AI-powered features leveraging multi-agent systems.

**Architecture Layers:**

1. **Client Layer**
   - Web UI (Next.js + React + TailwindCSS)
   - Mobile Apps (React Native - Phase 2)
   - Voice Interface (Web Speech API, Whisper)

2. **API Gateway Layer**
   - FastAPI Gateway
   - Authentication (JWT)
   - Rate Limiting
   - Request Routing

3. **Core Services Layer** (Python FastAPI Microservices)
   - Calendar Service: Event management
   - Task Service: Task tracking and carry-forward
   - Notification Service: Reminder scheduling and delivery
   - Voice Service: Voice command processing
   - Image Service: Photo upload and OCR preprocessing
   - User Service: User and family management

4. **AI/LLM Orchestration Layer** (Python)
   - AI Orchestrator: Routes requests to specialized agents
   - Image-to-Calendar Agent: OCR + Vision LLM
   - Voice Command Agent: Intent classification and entity extraction
   - Smart Reminder Agent: Context-aware reminder generation
   - Daily Summary Agent: Conversational summaries
   - Task Intelligence Agent: Task analysis and carry-forward logic

5. **LLM Provider Pool** (Multi-Provider Fallback)
   - Primary: OpenAI GPT-4 Turbo
   - Fallback 1: Anthropic Claude 3.5 Sonnet
   - Fallback 2: Google Gemini Pro
   - Fallback 3: Local LLM (Llama 3.1 70B on Lambda)

6. **Integration Layer**
   - Google Calendar API
   - Microsoft Graph API (Outlook)
   - Alexa Skills Kit
   - Google Assistant API
   - Twilio (SMS)
   - Firebase Cloud Messaging (Push)

7. **Data Layer**
   - PostgreSQL 15.4 (Primary database with SQLAlchemy ORM)
   - Redis 7.x (Caching, sessions, job queues)
   - Pinecone (Vector database for semantic search)
   - AWS S3 (Image storage)

8. **Infrastructure Layer** (AWS)
   - ECS Fargate: Container orchestration
   - RDS PostgreSQL: Managed database
   - ElastiCache Redis: Managed cache
   - Lambda: AI orchestration
   - SQS: Message queues
   - CloudWatch: Monitoring and logging
   - CloudFront/CloudFlare: CDN

### 9.2 Key Architectural Patterns

1. **Microservices Architecture:** Independent services, horizontal scaling
2. **Event-Driven Architecture:** Asynchronous communication via queues
3. **Multi-Agent AI:** Specialized agents for different AI tasks
4. **Circuit Breaker Pattern:** LLM fallback prevents cascading failures
5. **API Gateway Pattern:** Single entry point for all clients
6. **CQRS:** Separate read and write models for performance

### 9.3 Deployment Architecture

**Multi-AZ Deployment:**
- Availability Zone 1: API services, workers, web app
- Availability Zone 2: API services (standby), workers (standby)
- RDS Multi-AZ: Automatic failover
- ElastiCache Cluster: 3 shards with replication

**Scalability:**
- Auto-scaling: 2-20 ECS tasks per service based on CPU/memory
- Database: Read replicas for read-heavy operations
- CDN: CloudFlare for static assets and DDoS protection

**High Availability:**
- Target: 99.9% uptime (8.76 hours downtime/year)
- Load balancing: Application Load Balancer across AZs
- Database failover: <2 minutes (RDS Multi-AZ)
- Blue/Green deployments: Zero-downtime updates

---

## 10. Technology Stack

### 10.1 Backend Technologies

| Layer | Technology | Version | Justification |
|-------|------------|---------|---------------|
| **API Framework** | FastAPI | 0.109+ | Async/await, auto docs, Pydantic validation, high performance |
| **Language** | Python | 3.11+ | Best AI/ML ecosystem, async support, rapid development |
| **ORM** | SQLAlchemy | 2.0+ | Async support, type hints, mature ecosystem |
| **Migrations** | Alembic | 1.13+ | Version control for database schema |
| **Database** | PostgreSQL | 15.4 | ACID compliance, complex queries, JSON support, time-series |
| **Cache/Queue** | Redis | 7.x | Data structures, persistence, pub/sub, Lua scripting |
| **Task Queue** | Celery | 5.3+ | Distributed task processing, scheduling |
| **Validation** | Pydantic | 2.6+ | Runtime and static type validation (v2 is 5-50x faster) |
| **Auth** | JWT (python-jose) | 3.3+ | Stateless authentication, microservices-friendly |
| **Password Hashing** | passlib (bcrypt) | 1.7+ | Industry-standard password security |

### 10.2 Frontend Technologies

| Layer | Technology | Version | Justification |
|-------|------------|---------|---------------|
| **Framework** | Next.js | 14.x | SSR, image optimization, API routes, TypeScript support |
| **UI Library** | React | 18.x | Component-based, large ecosystem |
| **Language** | TypeScript | 5.x | Type safety, better DX, refactoring confidence |
| **CSS** | TailwindCSS | 3.4+ | Utility-first, customizable, dark mode support |
| **Components** | shadcn/ui | Latest | Accessible, customizable, Radix UI-based |
| **State** | Zustand | 4.x | Lightweight global state (where needed) |
| **Data Fetching** | TanStack Query | 5.x | Caching, optimistic updates, background refetching |
| **Forms** | React Hook Form | 7.x | Performance, minimal re-renders |
| **Validation** | Zod | 3.x | Type-safe validation with RHF integration |
| **Date Library** | date-fns | 3.x | Lightweight, tree-shakeable |

### 10.3 AI/ML Technologies

| Component | Technology | Model/Version | Use Case |
|-----------|------------|---------------|----------|
| **Primary LLM** | OpenAI API | GPT-4 Turbo | Complex reasoning, image-to-calendar, voice commands |
| **Fallback LLM 1** | Anthropic API | Claude 3.5 Sonnet | All tasks (backup) |
| **Fallback LLM 2** | Google Gemini API | Gemini Pro | Cost-effective fallback |
| **Fallback LLM 3** | Local LLM | Llama 3.1 70B | Final safety net (self-hosted) |
| **Speech-to-Text** | OpenAI Whisper API | whisper-1 | Voice transcription (95%+ accuracy) |
| **Text-to-Speech** | Browser API | Web Speech API | Voice feedback |
| **Computer Vision** | OpenAI Vision API | GPT-4 Vision | Calendar image interpretation |
| **OCR** | Tesseract + Azure CV | 5.x / v3.2 | Text extraction preprocessing |
| **Embeddings** | OpenAI Embeddings | text-embedding-3-small | Semantic search (1536 dimensions) |
| **Vector DB** | Pinecone | Cloud | Semantic search, context retrieval |
| **AI Framework** | LangChain | 0.1+ | Agent orchestration, prompt management |
| **ML Framework** | PyTorch | 2.2+ | Local LLM inference |

### 10.4 Infrastructure Technologies

| Component | Technology | Configuration |
|-----------|------------|---------------|
| **Compute** | AWS ECS Fargate | 0.5-2 vCPU, 1-4GB RAM per task |
| **Database** | AWS RDS PostgreSQL | db.r6g.xlarge, Multi-AZ |
| **Cache** | AWS ElastiCache Redis | cache.r6g.large, 3 shards, cluster mode |
| **Storage** | AWS S3 | Standard, lifecycle rules |
| **Queue** | AWS SQS | Standard queues, DLQ enabled |
| **Load Balancer** | AWS ALB | Application Load Balancer |
| **CDN** | CloudFlare | Pro plan ($20/mo) |
| **Monitoring** | AWS CloudWatch + X-Ray | Logs, metrics, distributed tracing |
| **Secrets** | AWS Secrets Manager | Auto-rotation enabled |
| **Container Registry** | AWS ECR | Docker images |

### 10.5 DevOps Technologies

| Tool | Version | Purpose |
|------|---------|---------|
| **CI/CD** | GitHub Actions | Automated testing and deployment |
| **IaC** | Terraform | 1.6+ | Infrastructure as Code |
| **Containers** | Docker | 24.x | Containerization |
| **Orchestration** | Docker Compose | 2.x | Local development |
| **Security Scanning** | Snyk + Trivy | Vulnerability detection |
| **Code Quality** | black, ruff, mypy | Formatting, linting, type checking |
| **Testing** | pytest | 7.4+ | Unit and integration tests |

---

## 11. Data Requirements

### 11.1 Data Models

**Core Entities:**

1. **Users**
   - UUID, email, password_hash, first_name, last_name, role
   - Preferences (JSONB): notification settings, default lead times
   - Created_at, updated_at

2. **Families**
   - UUID, name
   - Settings (JSONB): timezone, reminder preferences, voice settings
   - Created_at, updated_at

3. **Events**
   - UUID, family_id, created_by, title, description
   - Start_time, end_time, event_type, source
   - Location, calendar_image_id
   - Metadata (JSONB): recurrence, extraction_confidence, color
   - Created_at, updated_at

4. **Event_Attendees**
   - UUID, event_id, user_id, role (organizer/responsible/participant)

5. **Tasks**
   - UUID, family_id, assigned_to, created_by
   - Title, description, priority, status, due_date
   - Carry_forward_count, completed_at
   - Created_at, updated_at

6. **Reminders**
   - UUID, event_id OR task_id, user_id
   - Title, message, remind_at, priority, status
   - Channels (JSONB): ["push", "voice", "email"]
   - Sent_at, created_at

7. **Calendar_Images**
   - UUID, family_id, uploaded_by, image_url
   - Processing_status, extracted_events (JSONB), confidence_score
   - Processed_at, created_at

8. **Integrations**
   - UUID, user_id, integration_type (google_calendar, outlook, alexa)
   - Credentials (JSONB, encrypted), settings (JSONB)
   - Is_active, last_synced_at

### 11.2 Data Volume Estimates

**Per Family (2 adults, 2 children, 2 years):**
- Events: ~5,000 records (6-7 events/day)
- Tasks: ~1,000 records (1-2 tasks/day)
- Reminders: ~10,000 records (2-3 reminders per event)
- Calendar Images: ~50 records (2/month)
- Vector Embeddings: ~16,000 vectors

**For 1,000 Families:**
- Events: 5M records (~2 GB)
- Tasks: 1M records (~500 MB)
- Reminders: 10M records (~5 GB)
- Images (S3): ~50K images (~25 GB)
- Vectors (Pinecone): 16M vectors

**Database Size (1,000 families):** ~10-15 GB (including indexes)

### 11.3 Data Retention

| Data Type | Retention Period | Archival Strategy |
|-----------|------------------|-------------------|
| Events | 2 years active | Archive to cold storage after 2 years |
| Tasks | 1 year active | Delete after 1 year if completed |
| Reminders | 90 days | Delete after delivery + 90 days |
| Calendar Images | 6 months | Move to Glacier after 6 months |
| Audit Logs | 7 years | Compliance requirement |
| User Sessions | 7 days | Auto-delete expired sessions |

### 11.4 Data Security and Privacy

- **PII Encryption:** All user data encrypted at rest (AES-256)
- **Credentials Encryption:** OAuth tokens encrypted at application level
- **Data Isolation:** Family data strictly isolated (row-level security)
- **GDPR Compliance:** Data export and deletion on request
- **COPPA Compliance:** Parental consent for children under 13
- **Audit Trail:** All data access logged

---

## 12. Integration Requirements

### 12.1 External Calendar Integration

**INT-001: Google Calendar**
- **Protocol:** OAuth 2.0
- **API:** Google Calendar API v3
- **Sync Direction:** Bidirectional
- **Sync Frequency:** Every 15 minutes (configurable)
- **Features:**
  - Import events from selected Google calendars
  - Export CoupleCal events to Google Calendar
  - Real-time sync via webhooks (push notifications)
  - Conflict resolution (user chooses)
- **Authentication:** OAuth 2.0 with refresh token rotation
- **Rate Limits:** 1M queries/day per project (sufficient)

**INT-002: Microsoft Outlook Calendar (Phase 2)**
- **Protocol:** OAuth 2.0
- **API:** Microsoft Graph API
- **Sync Direction:** Bidirectional
- **Implementation:** Same pattern as Google Calendar

**INT-003: Apple iCloud Calendar (Phase 3)**
- **Protocol:** OAuth 2.0
- **API:** iCloud API (via third-party or CalDAV)

### 12.2 Smart Speaker Integration

**INT-004: Amazon Alexa**
- **Integration Type:** Alexa Skill
- **SDK:** ask-sdk-python
- **Features:**
  - Voice reminders (broadcast to Alexa devices)
  - Schedule queries ("Alexa, ask CoupleCal what's on my calendar")
  - Event creation ("Alexa, tell CoupleCal to add...")
- **Authentication:** Account linking (OAuth)
- **Certification Required:** Yes (Alexa Skill Store)

**INT-005: Google Home / Google Assistant**
- **Integration Type:** Google Assistant Action
- **SDK:** google-assistant-sdk (Python)
- **Features:**
  - Voice reminders (broadcast to Google Home devices)
  - Schedule queries
  - Event creation
- **Authentication:** Account linking (OAuth)
- **Certification Required:** Yes (Google Actions Store)

### 12.3 Communication Integrations

**INT-006: Push Notifications**
- **Service:** Firebase Cloud Messaging (FCM)
- **Platforms:** Web, iOS, Android
- **SDK:** Admin SDK (Python)
- **Features:**
  - Rich notifications (images, actions)
  - Priority levels (high/normal)
  - Click actions (deep link to event/task)

**INT-007: SMS Notifications**
- **Service:** Twilio
- **SDK:** twilio-python
- **Use Case:** Critical reminders (optional, paid feature)
- **Cost:** $0.0075 per SMS

**INT-008: Email Notifications**
- **Service:** SendGrid
- **SDK:** sendgrid-python
- **Features:**
  - Transactional emails (reminders, summaries)
  - HTML templates
  - Click tracking

### 12.4 AI/LLM Integrations

**INT-009: OpenAI API**
- **Models:** GPT-4 Turbo, GPT-4 Vision, Whisper, text-embedding-3-small
- **SDK:** openai-python
- **Rate Limits:** Tier-based (start with Pay-as-you-go)
- **Cost Management:** Caching, prompt optimization

**INT-010: Anthropic Claude API**
- **Model:** Claude 3.5 Sonnet
- **SDK:** anthropic-python
- **Use:** Fallback LLM

**INT-011: Google Gemini API**
- **Model:** Gemini Pro
- **SDK:** google-generativeai
- **Use:** Cost-effective fallback

**INT-012: Pinecone Vector Database**
- **SDK:** pinecone-client (Python)
- **Use:** Semantic search and context retrieval
- **Plan:** Starter ($70/mo) → Standard ($280/mo)

### 12.5 Third-Party Services

**INT-013: Traffic Data**
- **Service:** Google Maps API (Distance Matrix)
- **SDK:** googlemaps (Python)
- **Use:** Calculate travel time for smart reminders
- **Cost:** $5 per 1,000 requests (after free tier)

**INT-014: Location Services**
- **Service:** Browser Geolocation API (web), iOS/Android location APIs (mobile)
- **Use:** User location for reminder timing

---

## 13. Security Requirements

### 13.1 Authentication and Authorization

**SEC-001: User Authentication**
- **Method:** JWT (JSON Web Tokens)
- **Access Token Lifetime:** 15 minutes
- **Refresh Token Lifetime:** 7 days
- **Token Storage:** HttpOnly cookies (web), Secure storage (mobile)
- **Password Policy:**
  - Minimum 8 characters
  - At least 1 uppercase, 1 lowercase, 1 number
  - No common passwords (checked against breach database)
- **Password Hashing:** bcrypt (cost factor 12)

**SEC-002: Multi-Factor Authentication (MFA)**
- **Support:** TOTP (Time-based One-Time Password)
- **Implementation:** Optional for users, recommended
- **Providers:** Authy, Google Authenticator compatible

**SEC-003: OAuth 2.0 (Third-Party Logins)**
- **Providers:** Google, Apple, Microsoft
- **Flow:** Authorization Code Grant
- **Scopes:** Minimal (profile, email)

**SEC-004: Role-Based Access Control (RBAC)**
- **Roles:** Admin (family creator), Adult, Child, Caregiver
- **Permissions:**
  - Admin: Full access, manage family members
  - Adult: Create/edit all events, assign tasks
  - Child: View events, mark own tasks complete
  - Caregiver: View events, limited editing

### 13.2 Data Protection

**SEC-005: Encryption at Rest**
- **Database:** PostgreSQL with AES-256 encryption (RDS)
- **Object Storage:** S3 with server-side encryption (SSE-S3)
- **Redis:** Encryption at rest enabled (ElastiCache)
- **Application-Level:** Sensitive fields (OAuth tokens) encrypted with AES-256

**SEC-006: Encryption in Transit**
- **Protocol:** TLS 1.3 (minimum TLS 1.2)
- **Certificates:** Let's Encrypt (auto-renewal)
- **HTTPS Enforcement:** HSTS (HTTP Strict Transport Security)

**SEC-007: Secrets Management**
- **Service:** AWS Secrets Manager
- **Features:**
  - Automatic rotation (database credentials every 30 days)
  - Encryption at rest
  - Fine-grained access control (IAM)
- **Environment Variables:** Never commit to Git, use .env files (local) or Secrets Manager (production)

### 13.3 API Security

**SEC-008: Rate Limiting**
- **Per User:** 100 requests/minute
- **Per IP:** 1,000 requests/minute (prevent DDoS)
- **Implementation:** Redis-backed (token bucket algorithm)
- **Response:** 429 Too Many Requests with Retry-After header

**SEC-009: Input Validation**
- **Framework:** Pydantic (automatic validation)
- **SQL Injection:** Prevented by ORM (SQLAlchemy parameterized queries)
- **XSS:** Sanitize all user inputs, escape outputs
- **CSRF:** SameSite cookies, CSRF tokens for state-changing operations

**SEC-010: CORS (Cross-Origin Resource Sharing)**
- **Allowed Origins:** app.couplecal.com, localhost (dev only)
- **Credentials:** Allowed (for cookies)
- **Methods:** GET, POST, PUT, DELETE, OPTIONS

**SEC-011: Security Headers**
- **Implementation:** helmet middleware (FastAPI)
- **Headers:**
  - X-Frame-Options: DENY
  - X-Content-Type-Options: nosniff
  - Strict-Transport-Security: max-age=31536000
  - Content-Security-Policy: Defined per page

### 13.4 Privacy and Compliance

**SEC-012: GDPR Compliance (Europe)**
- **Data Portability:** Users can export all data (JSON format)
- **Right to Erasure:** Users can request data deletion (30-day retention for backups)
- **Consent:** Explicit consent for data processing
- **Data Processing Agreement:** With all third-party processors (AWS, OpenAI, etc.)

**SEC-013: CCPA Compliance (California)**
- **Right to Know:** Users can request what data is collected
- **Right to Delete:** Same as GDPR
- **Do Not Sell:** CoupleCal does not sell user data (explicit statement)

**SEC-014: COPPA Compliance (Children's Privacy)**
- **Age Gate:** Users confirm 18+ or provide parental consent
- **Parental Consent:** Verified via email (for children under 13)
- **Children's Data:** Minimal collection, no marketing to children

**SEC-015: Data Breach Response**
- **Detection:** Automated alerts, security monitoring
- **Response Time:** Notify affected users within 72 hours
- **Notification:** Email, in-app notification
- **Regulatory Reporting:** As required by law (GDPR, state laws)

### 13.5 Infrastructure Security

**SEC-016: Network Security**
- **VPC:** Private subnets for services, database, cache
- **Security Groups:** Least privilege (only necessary ports open)
- **WAF:** CloudFlare WAF (OWASP top 10 protection)
- **DDoS Protection:** CloudFlare (unlimited bandwidth)

**SEC-017: Monitoring and Logging**
- **Access Logs:** All API requests logged (CloudWatch)
- **Audit Trail:** All data modifications logged (who, what, when)
- **Security Events:** Failed login attempts, suspicious activity
- **Retention:** 90 days hot, 1 year archive

**SEC-018: Vulnerability Management**
- **Dependency Scanning:** Snyk (automated pull request checks)
- **Container Scanning:** Trivy (scan Docker images)
- **Penetration Testing:** Annual third-party audit
- **Bug Bounty:** Consider HackerOne (Phase 2)

---

## 14. Success Metrics and KPIs

### 14.1 Product Metrics

**User Acquisition:**
- Monthly Active Users (MAU): Target 1,000 by end of Year 1
- New Signups per Month: 100-200 (after public launch)
- Conversion Rate (Trial → Paid): >30%
- Referral Rate: >20% (word of mouth)

**User Engagement:**
- Daily Active Users (DAU): >50% of MAU
- Events Created per Family per Week: 10-15
- Voice Commands per Family per Week: 5-10
- Image Uploads per Family per Month: 2-4
- Average Session Duration: 5-10 minutes

**User Retention:**
- Week 1 Retention: >80%
- Month 1 Retention: >60%
- Month 3 Retention: >50%
- Month 6 Retention: >40%
- Churn Rate: <5% per month

### 14.2 Technical Metrics

**Performance:**
- API Response Time (p95): <500ms
- Web Page Load Time (p95): <2 seconds
- Voice Command End-to-End Latency: <5 seconds
- Image Processing Time: 15-30 seconds
- Uptime: >99.9% (8.76 hours downtime/year max)

**AI Performance:**
- Image-to-Calendar Accuracy: >90% (clear images)
- Voice Intent Classification Accuracy: >95%
- LLM Fallback Success Rate: >99.99%
- Smart Reminder User Rating: >4.0/5.0

**Reliability:**
- Error Rate: <0.1% (1 in 1,000 requests)
- Database Query Time (p95): <100ms
- Cache Hit Rate: >80% (Redis)
- Failed Deployments: <5% (rollback success >95%)

### 14.3 Business Metrics

**Revenue:**
- Monthly Recurring Revenue (MRR): $10,000 by Month 12
- Annual Recurring Revenue (ARR): $120,000 by Year 1
- Average Revenue Per User (ARPU): $15/month
- Lifetime Value (LTV): $180 (12 months avg retention)

**Cost Metrics:**
- Customer Acquisition Cost (CAC): <$50 (target <$30)
- LTV:CAC Ratio: >3:1
- Infrastructure Cost per Family: $2-4/month
- Gross Margin: >70%

**Product-Market Fit:**
- Net Promoter Score (NPS): >50 (promoters - detractors)
- Customer Satisfaction (CSAT): >4.5/5.0
- App Store Rating: >4.5/5.0
- Feature Request Volume: Track top 10 requests

### 14.4 AI-Specific Metrics

**Image-to-Calendar:**
- Images Processed per Day: 50-100 (for 1,000 families)
- Average Extraction Time: <30 seconds
- Events Extracted per Image: 5-10
- User Correction Rate: <10% (90% accept without edits)
- Model Fine-tuning Impact: +5% accuracy per quarter

**Voice Commands:**
- Voice Commands per Day: 500-1,000
- Intent Classification Errors: <5%
- Clarification Rate: <10% (need to ask follow-up)
- Voice User Satisfaction: >4.0/5.0

**Smart Reminders:**
- Reminders Sent per Day: 2,000-3,000
- On-Time Delivery Rate: >99%
- User Acknowledgment Rate: >80%
- Traffic-Adjusted Reminder Accuracy: >90%

### 14.5 Operational Metrics

**Support:**
- Average Response Time: <2 hours
- Resolution Time: <24 hours (95% of issues)
- Support Tickets per 100 Users per Month: <10

**Development Velocity:**
- Deployment Frequency: >2 per week
- Lead Time for Changes: <1 day (commit to production)
- Mean Time to Recovery (MTTR): <1 hour
- Change Failure Rate: <5%

---

## 15. Risks and Assumptions

### 15.1 Technical Risks

**RISK-001: AI/LLM Provider Outages**
- **Probability:** Medium (OpenAI had multiple outages in 2024)
- **Impact:** High (core features unavailable)
- **Mitigation:**
  - 4-tier LLM fallback (GPT-4 → Claude → Gemini → Local)
  - Circuit breaker pattern with health checks
  - Local LLM as final safety net
  - Cached responses for repeated queries
- **Residual Risk:** Low (99.99% availability with fallbacks)

**RISK-002: Image-to-Calendar Accuracy Below Target**
- **Probability:** Medium
- **Impact:** High (key differentiator)
- **Mitigation:**
  - Start with 80% accuracy, improve with fine-tuning
  - Human-in-the-loop for low-confidence events
  - Collect user corrections for model training
  - Hybrid approach (OCR + Vision LLM)
- **Residual Risk:** Medium (ongoing improvement needed)

**RISK-003: Database Scalability Issues**
- **Probability:** Low
- **Impact:** High (system unusable)
- **Mitigation:**
  - PostgreSQL read replicas for read-heavy ops
  - Database connection pooling (PgBouncer)
  - Query optimization and indexing
  - Sharding strategy if needed (Phase 3)
- **Residual Risk:** Low (proven architecture)

**RISK-004: Third-Party API Rate Limits**
- **Probability:** Medium (Google Calendar API, LLM providers)
- **Impact:** Medium (temporary degradation)
- **Mitigation:**
  - Respect rate limits (exponential backoff)
  - Batch operations where possible
  - User quotas (max 100 events/day)
  - Upgrade API tiers proactively
- **Residual Risk:** Low

### 15.2 Business Risks

**RISK-005: Low User Adoption**
- **Probability:** Medium (crowded market)
- **Impact:** Critical (business failure)
- **Mitigation:**
  - Focus on key differentiator (image-to-calendar)
  - Early beta program (100 families)
  - Product Hunt launch
  - Parenting blog partnerships
  - Referral incentives
- **Residual Risk:** Medium (market risk)

**RISK-006: High Customer Acquisition Cost (CAC)**
- **Probability:** Medium
- **Impact:** High (unprofitable unit economics)
- **Mitigation:**
  - Organic growth (word of mouth, referrals)
  - Content marketing (SEO, blog)
  - Freemium model (free tier with limits)
  - Partnership with schools
- **Residual Risk:** Medium (requires validation)

**RISK-007: Competitor Launch Similar Features**
- **Probability:** High (image-to-calendar is patentable but replicable)
- **Impact:** Medium (erosion of differentiator)
- **Mitigation:**
  - File provisional patent for image-to-calendar
  - Continuous innovation (add more AI features)
  - Build network effects (family data)
  - Superior execution and UX
- **Residual Risk:** Medium

### 15.3 Regulatory and Compliance Risks

**RISK-008: GDPR/CCPA Non-Compliance**
- **Probability:** Low
- **Impact:** Critical (legal liability, fines)
- **Mitigation:**
  - Privacy-by-design from day 1
  - Legal review before launch
  - DPA (Data Processing Agreements) with vendors
  - Annual compliance audit
- **Residual Risk:** Low

**RISK-009: COPPA Violation (Children's Data)**
- **Probability:** Low
- **Impact:** Critical (legal liability)
- **Mitigation:**
  - Age gate on signup
  - Parental consent for children <13
  - Minimal data collection for children
  - Legal counsel review
- **Residual Risk:** Low

### 15.4 Security Risks

**RISK-010: Data Breach**
- **Probability:** Low
- **Impact:** Critical (reputation damage, legal liability)
- **Mitigation:**
  - Encryption at rest and in transit
  - Regular security audits
  - Penetration testing
  - Bug bounty program (Phase 2)
  - Incident response plan
  - Cyber insurance
- **Residual Risk:** Low

**RISK-011: Account Takeover / Credential Stuffing**
- **Probability:** Medium
- **Impact:** High (user trust)
- **Mitigation:**
  - Rate limiting on login attempts
  - CAPTCHA after failed attempts
  - MFA (optional for users)
  - Password breach detection
  - Suspicious activity alerts
- **Residual Risk:** Low

### 15.5 Operational Risks

**RISK-012: Team Attrition (Key Person Risk)**
- **Probability:** Medium
- **Impact:** High (loss of knowledge)
- **Mitigation:**
  - Documentation of all systems
  - Knowledge sharing (code reviews, pair programming)
  - Redundancy in key roles
  - Competitive compensation
- **Residual Risk:** Medium

**RISK-013: Infrastructure Costs Higher Than Expected**
- **Probability:** Low-Medium
- **Impact:** Medium (reduced profitability)
- **Mitigation:**
  - Cost monitoring and alerts
  - Reserved instances for predictable workloads
  - Auto-scaling (scale down during low traffic)
  - LLM cost optimization (caching, right-sizing)
- **Residual Risk:** Low (costs are predictable)

### 15.6 Assumptions

**Assumption 1: User Willingness to Pay**
- **Assumption:** Users will pay $10-20/month for time savings
- **Validation:** Beta program pricing survey, competitor pricing analysis
- **Risk if False:** Need to pivot to freemium or lower pricing

**Assumption 2: AI Accuracy Sufficient**
- **Assumption:** 90% accuracy for image-to-calendar is acceptable
- **Validation:** User testing, feedback during beta
- **Risk if False:** Need more investment in AI accuracy before launch

**Assumption 3: Voice Interface Adoption**
- **Assumption:** Users will use voice commands regularly
- **Validation:** Usage analytics during beta
- **Risk if False:** De-prioritize voice features, focus on core value

**Assumption 4: Multi-Provider LLM Reliability**
- **Assumption:** At least one LLM provider will always be available
- **Validation:** Historical uptime data, fallback testing
- **Risk if False:** Need more robust fallback (e.g., queue and retry)

**Assumption 5: Regulatory Environment Stable**
- **Assumption:** GDPR, CCPA, COPPA remain current laws
- **Validation:** Monitor regulatory changes
- **Risk if False:** Need to adapt compliance strategy

---

## 16. Timeline and Milestones

### 16.1 Project Phases

**Phase 1: MVP Development (Months 1-4)**

**Month 1: Foundation**
- Week 1-2: Project setup, architecture finalization, team onboarding
- Week 3-4: Database schema, authentication, user management
- **Deliverables:**
  - AWS infrastructure provisioned
  - Database schema created (PostgreSQL)
  - User registration and login working
  - CI/CD pipeline operational

**Month 2: Core Features**
- Week 1-2: Calendar service (CRUD operations), event views
- Week 3-4: Task service, carry-forward logic
- **Deliverables:**
  - Manual event creation working
  - Task management functional
  - Basic web UI (calendar views)

**Month 3: AI Features**
- Week 1-2: Voice service (Whisper integration, intent classification)
- Week 3-4: Image-to-calendar service (OCR + Vision LLM)
- **Deliverables:**
  - Voice commands working (create event)
  - Image upload and extraction working (80%+ accuracy)
  - Smart reminder generation (basic)

**Month 4: Integrations & Polish**
- Week 1-2: Google Calendar sync, smart speaker setup (Alexa/Google Home)
- Week 3: Testing, bug fixes, performance optimization
- Week 4: Beta launch preparation, documentation
- **Deliverables:**
  - Google Calendar bidirectional sync
  - Alexa/Google Home reminders
  - Beta-ready MVP

**Milestone 1 (End of Month 4): MVP Launch to Beta Users**
- 100 beta families recruited
- All core features functional
- 95% test coverage
- <500ms API response time

---

**Phase 2: Beta Testing & Iteration (Months 5-6)**

**Month 5: Beta Program**
- Week 1: Onboard first 50 beta families
- Week 2-3: Collect feedback, fix critical bugs
- Week 4: Onboard remaining 50 beta families
- **Deliverables:**
  - 100 beta families active
  - Feedback survey responses
  - Top 10 bug fixes

**Month 6: Iteration & Improvement**
- Week 1-2: Implement top feature requests
- Week 3: Improve image-to-calendar accuracy (fine-tuning)
- Week 4: Performance optimization, stress testing
- **Deliverables:**
  - Image accuracy >90%
  - Voice accuracy >95%
  - 50+ beta families retained (>50%)

**Milestone 2 (End of Month 6): Beta Success Validation**
- 50+ active beta families
- 4.0+ user satisfaction rating
- <5% critical bugs
- 99%+ uptime during beta

---

**Phase 3: Public Launch Preparation (Months 7-8)**

**Month 7: Product Readiness**
- Week 1-2: Mobile app development (React Native)
- Week 3: Marketing materials (landing page, demo videos)
- Week 4: Pricing and payment integration (Stripe)
- **Deliverables:**
  - iOS and Android apps (beta)
  - Subscription billing working
  - Marketing website live

**Month 8: Launch Preparation**
- Week 1-2: Security audit, penetration testing
- Week 3: Load testing (simulate 1,000 users)
- Week 4: Final bug fixes, launch checklist
- **Deliverables:**
  - Security audit passed
  - Load testing successful (>99% success rate)
  - Go/No-Go decision

**Milestone 3 (End of Month 8): Public Launch**
- Product Hunt launch
- Press release distribution
- First 200 paying customers

---

**Phase 4: Growth & Expansion (Months 9-12)**

**Month 9-10: Feature Expansion**
- Advanced voice commands (update, delete events)
- Conflict detection and resolution
- Family insights and analytics
- Microsoft Outlook sync
- **Deliverables:**
  - Advanced features shipped
  - 500 paying customers

**Month 11-12: Optimization & Scale**
- Performance optimization (database tuning, caching)
- AI model fine-tuning (custom models)
- Partnership development (schools, organizations)
- International expansion preparation
- **Deliverables:**
  - 1,000 paying customers
  - <2 second response times at scale
  - First school partnership

**Milestone 4 (End of Month 12): Year 1 Goals Achieved**
- 1,000+ paying families
- $120,000 ARR
- 4.5+ app store rating
- Break-even or profitable

---

### 16.2 Gantt Chart (High-Level)

```
Month    1    2    3    4    5    6    7    8    9   10   11   12
         |====|====|====|====|====|====|====|====|====|====|====|====|
Foundation    ████
Core Features      ████
AI Features             ████
Integrations                 ████
Beta Testing                      ████████
Mobile Apps                                 ████
Launch Prep                                      ████
Public Launch                                         ██
Growth                                                   ████████████
```

### 16.3 Key Milestones

| Milestone | Target Date | Success Criteria |
|-----------|-------------|------------------|
| **M1: MVP Beta Launch** | End of Month 4 | 100 beta families, all core features working |
| **M2: Beta Validation** | End of Month 6 | 50+ retained families, 4.0+ rating |
| **M3: Public Launch** | End of Month 8 | 200 paying customers, security audit passed |
| **M4: Year 1 Goals** | End of Month 12 | 1,000 families, $120K ARR, break-even |
| **M5: Profitability** | Month 15 | Positive cash flow, >50% gross margin |
| **M6: Series A Readiness** | Month 18 | 5,000 families, $600K ARR, 60% retention |

---

## 17. Appendix

### 17.1 Glossary of Terms

| Term | Definition |
|------|------------|
| **AI Agent** | Specialized AI system designed for specific tasks (e.g., Image-to-Calendar Agent) |
| **ARPU** | Average Revenue Per User (monthly subscription revenue per family) |
| **ARR** | Annual Recurring Revenue (total subscription revenue annualized) |
| **CAC** | Customer Acquisition Cost (marketing spend / new customers) |
| **COPPA** | Children's Online Privacy Protection Act (US law for children's data) |
| **CQRS** | Command Query Responsibility Segregation (separate read/write data models) |
| **ECS Fargate** | AWS Elastic Container Service with serverless compute |
| **FastAPI** | Modern Python web framework for building APIs |
| **GPT-4 Vision** | OpenAI's multimodal model capable of understanding images |
| **JWT** | JSON Web Token (stateless authentication token) |
| **LangChain** | Framework for building applications with LLMs |
| **LLM** | Large Language Model (e.g., GPT-4, Claude, Gemini) |
| **LTV** | Lifetime Value (total revenue from customer over their lifetime) |
| **MAU** | Monthly Active Users (unique users active in a month) |
| **MFA** | Multi-Factor Authentication (two-step verification) |
| **MRR** | Monthly Recurring Revenue (subscription revenue per month) |
| **NFR** | Non-Functional Requirement (performance, security, etc.) |
| **NPS** | Net Promoter Score (user satisfaction metric) |
| **OCR** | Optical Character Recognition (text extraction from images) |
| **ORM** | Object-Relational Mapping (database abstraction layer) |
| **RDS** | Amazon Relational Database Service (managed PostgreSQL) |
| **RPO** | Recovery Point Objective (acceptable data loss duration) |
| **RTO** | Recovery Time Objective (target recovery time) |
| **SLA** | Service Level Agreement (uptime guarantee) |
| **SQLAlchemy** | Python ORM for database access |
| **STT** | Speech-to-Text (audio transcription) |
| **TTS** | Text-to-Speech (voice synthesis) |
| **Whisper** | OpenAI's speech recognition model |

### 17.2 Acronyms

- **API:** Application Programming Interface
- **AWS:** Amazon Web Services
- **CDN:** Content Delivery Network
- **CI/CD:** Continuous Integration / Continuous Deployment
- **CORS:** Cross-Origin Resource Sharing
- **CRUD:** Create, Read, Update, Delete
- **CSRF:** Cross-Site Request Forgery
- **CSV:** Comma-Separated Values
- **GDPR:** General Data Protection Regulation
- **HTTPS:** Hypertext Transfer Protocol Secure
- **IaaS:** Infrastructure as a Service
- **JSON:** JavaScript Object Notation
- **REST:** Representational State Transfer
- **S3:** Simple Storage Service (AWS)
- **SDK:** Software Development Kit
- **SQS:** Simple Queue Service (AWS)
- **SSL/TLS:** Secure Sockets Layer / Transport Layer Security
- **UI/UX:** User Interface / User Experience
- **UUID:** Universally Unique Identifier
- **VPC:** Virtual Private Cloud
- **WAF:** Web Application Firewall
- **XSS:** Cross-Site Scripting

### 17.3 References

**Technical Documentation:**
- FastAPI Documentation: https://fastapi.tiangolo.com/
- SQLAlchemy 2.0 Docs: https://docs.sqlalchemy.org/en/20/
- LangChain Python Docs: https://python.langchain.com/
- OpenAI API Reference: https://platform.openai.com/docs/
- AWS ECS Documentation: https://docs.aws.amazon.com/ecs/

**Architectural Decisions:**
- See: `docs/decisions/ARCHITECTURAL_DECISIONS_AND_TRADEOFFS.md`

**System Architecture:**
- See: `docs/architecture/01_ARCHITECTURE_OVERVIEW.md`
- See: `docs/architecture/02_AI_AGENT_ARCHITECTURE.md`

**Data Models:**
- See: `docs/architecture/03_DATA_MODELS_AND_SCHEMA.md`

**User Flows:**
- See: `docs/architecture/04_USER_FLOWS_AND_SEQUENCES.md`

**Deployment:**
- See: `docs/architecture/05_DEPLOYMENT_AND_INFRASTRUCTURE.md`

**Technology Stack:**
- See: `docs/architecture/06_TECHNOLOGY_STACK.md`

### 17.4 Contact Information

**Project Owner:** [Name, Email]
**Technical Lead:** [Name, Email]
**Product Manager:** [Name, Email]

### 17.5 Document Change Log

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-11-10 | [Author] | Initial BRD creation |

---

**End of Business Requirements Document**

---

**Document Approval:**

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Product Owner | | | |
| Technical Lead | | | |
| Business Sponsor | | | |
| Legal/Compliance | | | |

---

**Next Steps:**
1. Review and approval by stakeholders
2. Technical design documents (already created)
3. Development sprint planning
4. Beta program recruitment
5. Infrastructure provisioning
