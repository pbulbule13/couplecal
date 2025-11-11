# CoupleCal: Architectural Decisions and Trade-offs

## Overview

This document captures all major architectural decisions, their rationale, trade-offs considered, and why specific choices were made over alternatives. Each decision is documented using the Architecture Decision Record (ADR) format.

---

## Table of Contents

1. [ADR-001: Multi-Agent AI Architecture vs Monolithic AI](#adr-001-multi-agent-ai-architecture-vs-monolithic-ai)
2. [ADR-002: Microservices vs Monolithic Backend](#adr-002-microservices-vs-monolithic-backend)
3. [ADR-003: PostgreSQL vs NoSQL Database](#adr-003-postgresql-vs-nosql-database)
4. [ADR-004: ECS Fargate vs Kubernetes vs EC2](#adr-004-ecs-fargate-vs-kubernetes-vs-ec2)
5. [ADR-005: Multiple LLM Providers vs Single Provider](#adr-005-multiple-llm-providers-vs-single-provider)
6. [ADR-006: Next.js (React) vs Vue.js vs Angular](#adr-006-nextjs-react-vs-vuejs-vs-angular)
7. [ADR-007: Redis vs Memcached for Caching](#adr-007-redis-vs-memcached-for-caching)
8. [ADR-008: JWT vs Session-Based Authentication](#adr-008-jwt-vs-session-based-authentication)
9. [ADR-009: RESTful API vs GraphQL](#adr-009-restful-api-vs-graphql)
10. [ADR-010: Vector Database for Semantic Search](#adr-010-vector-database-for-semantic-search)
11. [ADR-011: Whisper for Speech-to-Text](#adr-011-whisper-for-speech-to-text)
12. [ADR-012: SQS vs Kafka for Message Queue](#adr-012-sqs-vs-kafka-for-message-queue)
13. [ADR-013: Blue/Green Deployment Strategy](#adr-013-bluegreen-deployment-strategy)
14. [ADR-014: Prisma ORM vs Raw SQL](#adr-014-prisma-orm-vs-raw-sql)
15. [ADR-015: CloudFlare CDN vs AWS CloudFront](#adr-015-cloudflare-cdn-vs-aws-cloudfront)

---

## ADR-001: Multi-Agent AI Architecture vs Monolithic AI

**Status**: ✅ Accepted

**Date**: 2025-11-10

### Context

CoupleCal requires AI for multiple tasks: image-to-calendar extraction, voice command parsing, smart reminder generation, daily summaries, and task intelligence. We need to decide between:

1. **Multi-Agent Architecture**: Specialized AI agents for each task
2. **Monolithic AI**: Single AI system handling all tasks

### Decision

**We chose Multi-Agent AI Architecture.**

### Rationale

**Advantages of Multi-Agent**:
- **Specialization**: Each agent optimized for its specific task with tailored prompts
- **Independence**: Failure in one agent doesn't affect others
- **Scalability**: Scale agents independently based on load
- **Cost Optimization**: Use different models for different tasks (GPT-4 for complex, GPT-3.5 for simple)
- **Prompt Management**: Easier to maintain and iterate on specialized prompts
- **Parallel Processing**: Multiple agents can work concurrently

**Disadvantages of Multi-Agent**:
- **Complexity**: More components to manage and orchestrate
- **Latency**: Potential overhead in routing and coordination
- **Context Sharing**: Requires explicit context passing between agents

**Disadvantages of Monolithic AI**:
- **Single Point of Failure**: One model failure affects all features
- **Lack of Optimization**: Can't right-size models for task complexity
- **Prompt Bloat**: Single prompt trying to handle all scenarios becomes unwieldy
- **Cost**: Forced to use highest-tier model for all tasks (expensive)

### Trade-offs Accepted

- **Added Complexity**: We accept the operational complexity of managing multiple agents
- **Orchestration Overhead**: We accept the added latency of routing requests (minimal with proper caching)

### Alternatives Considered

1. **Hybrid Approach**: Some tasks use specialized agents, others use a general agent
   - **Rejected**: Adds even more complexity without clear benefits

2. **Function Calling (Single LLM)**: Use GPT-4's function calling for all tasks
   - **Rejected**: Still requires LLM call for routing, doesn't solve right-sizing problem

### Consequences

- ✅ Better performance and cost efficiency
- ✅ Easier to debug and improve individual capabilities
- ✅ More resilient system (isolated failures)
- ⚠️ Requires robust orchestration layer
- ⚠️ More infrastructure to monitor

---

## ADR-002: Microservices vs Monolithic Backend

**Status**: ✅ Accepted

**Date**: 2025-11-10

### Context

CoupleCal backend needs to handle multiple domains: calendar, tasks, notifications, voice, image processing, and user management.

### Decision

**We chose Microservices Architecture.**

### Rationale

**Advantages of Microservices**:
- **Independent Scaling**: Scale voice service separately from calendar service
- **Technology Flexibility**: Use Python for AI, Node.js for API, Go for high-throughput services
- **Fault Isolation**: Image processing failure doesn't bring down calendar API
- **Team Independence**: Different teams can work on different services
- **Deployment Flexibility**: Deploy updates to one service without touching others

**Disadvantages of Microservices**:
- **Operational Complexity**: More services to deploy and monitor
- **Network Latency**: Inter-service communication adds latency
- **Distributed Transactions**: Harder to maintain consistency across services
- **Debugging Complexity**: Distributed tracing required

**Advantages of Monolith**:
- **Simplicity**: Single deployment, easier to debug
- **Performance**: No network overhead for internal calls
- **Transactions**: ACID transactions within single database

**Disadvantages of Monolith**:
- **Scaling**: Must scale entire application, even if only one feature needs it
- **Deployment Risk**: One bug can bring down entire system
- **Technology Lock-in**: Stuck with single technology stack

### Trade-offs Accepted

- **Operational Complexity**: We accept the added operational burden for better scalability
- **Network Latency**: We mitigate with service mesh and caching
- **Learning Curve**: Team needs to learn distributed systems patterns

### Design Decisions to Mitigate Risks

1. **API Gateway Pattern**: Single entry point for all client requests
2. **Service Mesh**: Use AWS App Mesh for service-to-service communication
3. **Saga Pattern**: For distributed transactions (e.g., create event + reminder + notification)
4. **Circuit Breaker**: Prevent cascading failures
5. **Centralized Logging**: ELK stack for aggregated logs
6. **Distributed Tracing**: AWS X-Ray for request flow visibility

### Alternatives Considered

1. **Modular Monolith**: Single deployment with well-defined module boundaries
   - **Rejected**: Doesn't solve independent scaling problem

2. **Serverless (Lambda-only)**: All logic in Lambda functions
   - **Rejected**: Cold start latency unacceptable for real-time features

### Consequences

- ✅ Can scale individual services based on demand
- ✅ Faster feature development (team independence)
- ✅ Better fault isolation
- ⚠️ Requires DevOps expertise
- ⚠️ Higher infrastructure costs initially (more services running)

---

## ADR-003: PostgreSQL vs NoSQL Database

**Status**: ✅ Accepted

**Date**: 2025-11-10

### Context

CoupleCal needs to store structured data (events, tasks, users) with complex relationships and querying requirements.

### Decision

**We chose PostgreSQL as the primary database.**

### Rationale

**Why PostgreSQL?**
- **ACID Compliance**: Critical for calendar events and task management
- **Complex Queries**: Need JOINs for events + attendees + reminders
- **Transactions**: Multi-table operations (create event + reminder + notification)
- **Data Integrity**: Foreign keys, constraints, and triggers
- **JSON Support**: Can store flexible metadata as JSONB
- **Mature Ecosystem**: Excellent tooling, ORMs (Prisma), and extensions
- **Full-Text Search**: Built-in search without additional service
- **Time-Series Data**: Native support for timestamp queries (critical for calendar)

**Why Not NoSQL (MongoDB, DynamoDB)?**

**MongoDB**:
- ❌ Weaker consistency guarantees (eventual consistency)
- ❌ No foreign key constraints (data integrity risk)
- ❌ Complex queries require aggregation pipeline (harder to maintain)
- ✅ Better for unstructured data (not our use case)
- ✅ Horizontal scaling (can achieve with PostgreSQL + read replicas)

**DynamoDB**:
- ❌ Complex data modeling (need to denormalize heavily)
- ❌ Limited querying (only by partition key + sort key)
- ❌ No JOINs (would need multiple queries and client-side joins)
- ✅ Infinite scaling (not needed for family app)
- ✅ Managed service (PostgreSQL RDS is also managed)

**Cassandra**:
- ❌ Eventual consistency (unacceptable for calendar)
- ❌ No JOINs (major limitation)
- ✅ Massive scale (overkill for this use case)

### Trade-offs Accepted

- **Scaling Complexity**: PostgreSQL requires more planning for horizontal scaling
  - **Mitigation**: Read replicas for read-heavy operations, connection pooling
- **Schema Rigidity**: Schema changes require migrations
  - **Mitigation**: Use JSONB for flexible fields, plan schema carefully

### Hybrid Approach

We use **polyglot persistence**:
- **PostgreSQL**: Primary data (events, tasks, users)
- **Redis**: Caching, sessions, job queues
- **Vector DB (Pinecone)**: Semantic search and embeddings
- **S3**: Image storage

### Alternatives Considered

1. **PostgreSQL + TimescaleDB**: For time-series optimization
   - **Considered for Phase 2**: If we need advanced analytics

2. **CockroachDB**: Distributed SQL with PostgreSQL compatibility
   - **Rejected**: Overkill for initial scale, higher costs

### Consequences

- ✅ Strong consistency and data integrity
- ✅ Rich querying capabilities
- ✅ Excellent tooling and ecosystem
- ⚠️ Requires read replicas for read-heavy workloads
- ⚠️ Vertical scaling limits (mitigated by choosing large instance)

---

## ADR-004: ECS Fargate vs Kubernetes vs EC2

**Status**: ✅ Accepted

**Date**: 2025-11-10

### Context

Need to decide on container orchestration platform for running CoupleCal services.

### Decision

**We chose AWS ECS Fargate.**

### Rationale

**ECS Fargate Advantages**:
- **Serverless Containers**: No server management, AWS handles infrastructure
- **Cost-Effective**: Pay only for vCPU and memory used
- **AWS Integration**: Native integration with ALB, CloudWatch, Secrets Manager, IAM
- **Automatic Scaling**: Built-in auto-scaling with simple configuration
- **Security**: Task-level IAM roles, VPC integration
- **Learning Curve**: Simpler than Kubernetes

**Kubernetes (EKS) Disadvantages**:
- ❌ Steep learning curve (need Kubernetes expertise)
- ❌ Operational complexity (even managed EKS requires worker node management)
- ❌ Higher costs (control plane + worker nodes + management overhead)
- ❌ Overkill for our scale (designed for massive clusters)
- ✅ Better for multi-cloud (not a requirement)
- ✅ Rich ecosystem (not critical for our needs)

**EC2 Disadvantages**:
- ❌ Server management burden (patching, scaling, monitoring)
- ❌ Manual orchestration (would need custom scripts)
- ❌ Less efficient resource utilization
- ✅ Maximum control (not needed)
- ✅ Lower latency (marginal difference)

### Trade-offs Accepted

- **AWS Lock-in**: ECS is AWS-specific (acceptable, not planning multi-cloud)
- **Less Flexibility**: Can't use Kubernetes ecosystem tools
  - **Mitigation**: AWS provides equivalents (Service Mesh, Service Discovery)

### When to Reconsider

Switch to Kubernetes if:
1. Multi-cloud becomes a requirement
2. Need advanced orchestration features (StatefulSets, DaemonSets)
3. Team acquires Kubernetes expertise

### Cost Comparison (Monthly, 10 Tasks)

| Platform | Infrastructure | Networking | Total |
|----------|----------------|------------|-------|
| ECS Fargate | $300 | $50 | **$350** |
| EKS + Fargate | $75 (control plane) + $300 | $50 | **$425** |
| EKS + EC2 | $75 + $200 (t3.large nodes) | $50 | **$325** |
| EC2 only | $200 | $50 | **$250** |

**Winner**: ECS Fargate for managed simplicity despite slightly higher cost.

### Consequences

- ✅ Minimal operational overhead
- ✅ Fast time-to-production
- ✅ Easy auto-scaling
- ⚠️ AWS lock-in
- ⚠️ Limited to AWS ecosystem

---

## ADR-005: Multiple LLM Providers vs Single Provider

**Status**: ✅ Accepted

**Date**: 2025-11-10

### Context

CoupleCal is mission-critical (pickups, appointments). AI/LLM failures are unacceptable. Need to decide on LLM provider strategy.

### Decision

**We chose Multi-Provider Fallback Strategy with 4 tiers.**

### Rationale

**Why Multiple Providers?**
- **Zero-Failure Requirement**: Can't miss a pickup because OpenAI is down
- **Cost Optimization**: Use cheaper models when primary is expensive
- **Vendor Diversity**: Not dependent on single vendor's pricing/policies
- **Performance**: Failover to faster provider if primary is slow

**Fallback Hierarchy**:
1. **Primary**: OpenAI GPT-4 Turbo (best accuracy, reasonable cost)
2. **Fallback 1**: Anthropic Claude 3.5 (excellent reasoning, lower cost)
3. **Fallback 2**: Google Gemini Pro (cheapest, good for simple tasks)
4. **Fallback 3**: Local LLM (Llama 3.1 70B on Lambda) - final safety net

**Why Not Single Provider?**

**Single Provider Risks**:
- ❌ Service outages (OpenAI had multiple outages in 2024)
- ❌ Rate limiting (sudden traffic spike could exhaust quota)
- ❌ Cost unpredictability (vendor can raise prices)
- ❌ Single point of failure (unacceptable for mission-critical app)

### Trade-offs Accepted

- **Complexity**: Managing 4 different LLM APIs and prompt variations
  - **Mitigation**: Abstraction layer, unified interface
- **Cost**: Paying for standby capacity in fallbacks
  - **Mitigation**: Fallbacks only triggered on failure (rare)
- **Consistency**: Different models may produce slightly different outputs
  - **Mitigation**: Rigorous testing, prompt engineering for consistency

### Cost Analysis

**Scenario: 100K requests/month**

| Scenario | Primary | Fallback 1 | Fallback 2 | Local | Total Cost |
|----------|---------|------------|------------|-------|------------|
| No failures | $300 | $0 | $0 | $0 | **$300** |
| 5% primary failure | $285 | $10 | $0 | $0 | **$295** |
| 10% primary failure | $270 | $20 | $2 | $0 | **$292** |
| 20% primary failure | $240 | $35 | $5 | $1 | **$281** |

**Insight**: Multi-provider fallback actually reduces costs during outages while ensuring reliability.

### Implementation Strategy

```python
class LLMOrchestrator:
    providers = [
        OpenAIProvider(),       # Primary
        AnthropicProvider(),    # Fallback 1
        GeminiProvider(),       # Fallback 2
        LocalLLMProvider()      # Fallback 3
    ]

    async def generate(self, prompt):
        for provider in self.providers:
            if not provider.is_healthy():
                continue
            try:
                return await provider.generate(prompt)
            except Exception as e:
                log_failure(provider, e)
                continue
        raise AllProvidersFailedError()
```

### Alternatives Considered

1. **Single Provider with Retry**: Just retry OpenAI on failure
   - **Rejected**: If OpenAI is down, retries won't help

2. **OpenAI + Azure OpenAI**: Use Azure OpenAI as fallback
   - **Rejected**: Same model, same issues (just different endpoint)

3. **Open-Source Only**: Use only local LLMs
   - **Rejected**: Accuracy too low for complex tasks (image-to-calendar)

### Consequences

- ✅ **99.99% uptime** for AI features
- ✅ Cost reduction during primary outages
- ✅ Vendor independence
- ⚠️ Complexity in managing multiple providers
- ⚠️ Need to maintain prompt variations for each provider

---

## ADR-006: Next.js (React) vs Vue.js vs Angular

**Status**: ✅ Accepted

**Date**: 2025-11-10

### Context

Need to choose frontend framework for CoupleCal web application. Requirements: SSR, SEO, performance, elegant UI, voice integration.

### Decision

**We chose Next.js (React).**

### Rationale

**Next.js Advantages**:
- **Server-Side Rendering (SSR)**: Fast initial page load, SEO-friendly
- **Static Site Generation (SSG)**: Pre-render marketing pages for speed
- **API Routes**: Backend API endpoints in same project (simple integrations)
- **Image Optimization**: Automatic image optimization (important for calendar images)
- **TypeScript Support**: First-class TypeScript integration
- **Ecosystem**: Largest ecosystem (more libraries, more developers)
- **Performance**: Automatic code splitting, lazy loading
- **Vercel Deployment**: Easy deployment (though we're using AWS)

**Vue.js (Nuxt.js) Comparison**:
- ✅ Simpler learning curve
- ✅ Smaller bundle size
- ❌ Smaller ecosystem (fewer libraries)
- ❌ Less widespread adoption (harder to hire)

**Angular Comparison**:
- ✅ Enterprise-grade (strong architecture)
- ✅ TypeScript by default
- ❌ Steeper learning curve
- ❌ Larger bundle size
- ❌ More opinionated (less flexibility)
- ❌ Slower development velocity

### Feature-by-Feature Analysis

| Feature | Next.js | Nuxt.js | Angular | Winner |
|---------|---------|---------|---------|--------|
| Learning Curve | Medium | Easy | Hard | Nuxt |
| Performance | Excellent | Excellent | Good | Tie |
| Ecosystem | Huge | Medium | Large | Next.js |
| TypeScript | Excellent | Good | Native | Tie |
| SSR | Native | Native | Requires work | Tie |
| Community | Largest | Growing | Large | Next.js |
| Voice Integration | Many libraries | Few libraries | Some libraries | Next.js |

### Trade-offs Accepted

- **Complexity**: Next.js can be complex for simple apps (acceptable, we have complex requirements)
- **Opinionated Routing**: File-based routing (actually a benefit for our use case)

### UI Library Decision

**We chose TailwindCSS + shadcn/ui** for component library:
- **TailwindCSS**: Utility-first CSS, highly customizable, elegant designs
- **shadcn/ui**: Unstyled, accessible components (easy to customize)
- **Alternatives Considered**:
  - Material-UI: Too opinionated, harder to achieve custom design
  - Ant Design: Primarily for enterprise admin panels
  - Chakra UI: Good alternative, but TailwindCSS has more momentum

### Consequences

- ✅ Fast development with large ecosystem
- ✅ Excellent performance and SEO
- ✅ Easy to hire React developers
- ✅ Great tooling and DX (Developer Experience)
- ⚠️ Larger bundle size than Vue (mitigated by code splitting)
- ⚠️ React's learning curve for complex patterns (Context, Hooks)

---

## ADR-007: Redis vs Memcached for Caching

**Status**: ✅ Accepted

**Date**: 2025-11-10

### Context

Need distributed caching for:
- Session management
- LLM response caching
- Reminder job queue
- Rate limiting

### Decision

**We chose Redis (ElastiCache).**

### Rationale

**Redis Advantages**:
- **Data Structures**: Lists, sets, sorted sets (needed for reminder queue)
- **Persistence**: Can persist to disk (session recovery after restart)
- **Pub/Sub**: For real-time notifications (WebSocket server coordination)
- **Transactions**: Atomic operations (important for rate limiting)
- **TTL**: Built-in expiration (critical for cache invalidation)
- **Lua Scripting**: Complex operations server-side (rate limiting logic)

**Memcached Advantages**:
- ✅ Simpler (less features)
- ✅ Multi-threaded (better CPU utilization)
- ✅ Lower memory overhead
- ❌ No data structures (only key-value)
- ❌ No persistence
- ❌ No pub/sub

### Use Cases Requiring Redis

1. **Reminder Queue**: Sorted set by timestamp
   ```redis
   ZADD reminder_queue 1699632000 "reminder_id_123"
   ZRANGEBYSCORE reminder_queue 0 {current_time}
   ```

2. **Pub/Sub for WebSockets**: Notify all WebSocket servers of new event
   ```redis
   PUBLISH calendar_updates "new_event:event_id_123"
   ```

3. **Rate Limiting**: Atomic increment with TTL
   ```redis
   INCR rate_limit:user123
   EXPIRE rate_limit:user123 60
   ```

4. **Session Management**: Hash with automatic expiration
   ```redis
   HSET session:abc123 user_id "uuid" last_activity "timestamp"
   EXPIRE session:abc123 86400
   ```

### Trade-offs Accepted

- **Higher Memory Usage**: Redis uses more memory than Memcached
  - **Mitigation**: Right-size instance, use eviction policies
- **Single-Threaded**: Redis is single-threaded per instance
  - **Mitigation**: Use cluster mode (multiple shards)

### Cost Comparison (Monthly, Production Load)

| Option | Configuration | Cost |
|--------|---------------|------|
| Redis Cluster | cache.r6g.large x3 shards | $600 |
| Memcached | cache.r6g.large x3 nodes | $450 |
| **Savings with Memcached** | | **$150/month** |

**Decision**: Redis is worth the extra $150/month for required features.

### Consequences

- ✅ Powerful data structures for complex use cases
- ✅ Persistence for session recovery
- ✅ Pub/Sub for real-time features
- ⚠️ Higher cost than Memcached
- ⚠️ Single-threaded (mitigated by clustering)

---

## ADR-008: JWT vs Session-Based Authentication

**Status**: ✅ Accepted

**Date**: 2025-11-10

### Context

Need to authenticate users across web app, mobile app (future), and voice commands.

### Decision

**We chose JWT (JSON Web Tokens) with refresh tokens.**

### Rationale

**JWT Advantages**:
- **Stateless**: No server-side session storage (reduces database load)
- **Scalability**: Works across multiple API servers (no sticky sessions)
- **Mobile-Friendly**: Easy token management in mobile apps
- **Microservices**: Each service can verify token independently
- **Payload**: Can include user metadata (reduces database lookups)

**Session-Based Advantages**:
- ✅ Revocable (can invalidate session server-side)
- ✅ Smaller cookie size
- ❌ Requires server-side storage (Redis)
- ❌ Sticky sessions or shared session store

### Hybrid Approach

**We use JWT + Redis for best of both worlds**:
1. **Access Token (JWT)**: Short-lived (15 minutes), stateless
2. **Refresh Token**: Long-lived (7 days), stored in Redis
3. **Revocation**: Blacklist JWTs in Redis if user logs out

```javascript
// Token structure
{
  "access_token": {
    "sub": "user_id",
    "family_id": "family_id",
    "exp": 1699632900  // 15 minutes
  },
  "refresh_token": {
    "jti": "unique_id",  // Stored in Redis
    "exp": 1700236800    // 7 days
  }
}
```

### Security Measures

1. **HttpOnly Cookies**: Prevent XSS attacks
2. **Short Access Token Lifetime**: Limit damage if compromised
3. **Refresh Token Rotation**: New refresh token on each use
4. **Token Revocation**: Blacklist in Redis on logout
5. **CSRF Protection**: SameSite cookie attribute

### Trade-offs Accepted

- **Token Size**: JWT is larger than session ID
  - **Mitigation**: Use short-lived tokens, minimize payload
- **Cannot Revoke Access Token**: Must wait for expiration
  - **Mitigation**: Short 15-minute lifetime

### Alternatives Considered

1. **Session-Only**: Store all sessions in Redis
   - **Rejected**: Higher Redis load, requires sticky sessions

2. **JWT-Only (No Refresh)**: Single long-lived JWT
   - **Rejected**: Security risk if token compromised

### Consequences

- ✅ Scalable across multiple API servers
- ✅ Works well with microservices
- ✅ Mobile-friendly
- ⚠️ Requires Redis for refresh token management
- ⚠️ Cannot instantly revoke access tokens (15-min max exposure)

---

## ADR-009: RESTful API vs GraphQL

**Status**: ✅ Accepted (with GraphQL for specific use cases)

**Date**: 2025-11-10

### Context

Need to design API for frontend to backend communication.

### Decision

**We chose RESTful API as primary with GraphQL for complex queries.**

### Rationale

**REST Advantages**:
- **Simplicity**: Easy to understand, standard HTTP methods
- **Caching**: HTTP caching works out of the box
- **Tooling**: Abundant tooling (Postman, Swagger, API Gateway)
- **Browser Support**: Direct fetch() calls, no extra libraries
- **Performance**: Lower overhead than GraphQL for simple queries

**GraphQL Advantages**:
- **Flexible Queries**: Client specifies exactly what data it needs
- **Single Request**: Fetch related data in one request (no over-fetching)
- **Type Safety**: Strong typing with schema
- **Real-Time**: Built-in subscription support
- ❌ **Complexity**: Harder to implement and optimize
- ❌ **Caching**: HTTP caching doesn't work (all requests to /graphql)
- ❌ **Learning Curve**: Steeper for backend and frontend developers

### Hybrid Approach

**REST for Standard CRUD**:
```
POST   /api/events        # Create event
GET    /api/events/:id    # Get event
PUT    /api/events/:id    # Update event
DELETE /api/events/:id    # Delete event
GET    /api/events        # List events (with filters)
```

**GraphQL for Complex Queries**:
```graphql
# Calendar dashboard: events + tasks + reminders in one request
query DashboardData($date: Date!) {
  events(date: $date) {
    id
    title
    start
    end
    attendees {
      id
      name
    }
  }
  tasks(status: "pending") {
    id
    title
    priority
    assignedTo {
      name
    }
  }
  reminders(date: $date) {
    id
    message
    remindAt
  }
}
```

### When to Use GraphQL

- **Dashboard/Complex Views**: Multiple entities with relations
- **Mobile App**: Reduce requests and bandwidth
- **Dynamic UIs**: User-driven data requirements

### When to Use REST

- **Simple CRUD**: Standard create, read, update, delete
- **File Uploads**: Multipart form data
- **Webhooks**: External services expect REST
- **Caching**: Need HTTP caching

### Trade-offs Accepted

- **Dual API Maintenance**: Need to maintain both REST and GraphQL
  - **Mitigation**: GraphQL wraps existing REST services
- **Learning Curve**: Team needs GraphQL knowledge
  - **Mitigation**: Start with REST, add GraphQL incrementally

### Consequences

- ✅ Flexibility to use right tool for right use case
- ✅ Simple APIs remain simple (REST)
- ✅ Complex queries optimized (GraphQL)
- ⚠️ Two API paradigms to maintain
- ⚠️ Need to educate team on when to use which

---

## ADR-010: Vector Database for Semantic Search

**Status**: ✅ Accepted

**Date**: 2025-11-10

### Context

Need semantic search for:
- "When was the last piano class?" (find similar events)
- Context retrieval for LLM prompts
- Pattern detection ("Has this task been delayed before?")

### Decision

**We chose Pinecone as managed vector database.**

### Rationale

**Why Vector Database?**
- **Semantic Search**: Find events by meaning, not just keywords
- **Context for LLMs**: Retrieve relevant historical data
- **Similarity Matching**: Find similar events, patterns

**Pinecone vs Alternatives**:

| Feature | Pinecone | Weaviate | Milvus | pgvector (Postgres) |
|---------|----------|----------|--------|---------------------|
| Managed | ✅ | ✅ | ❌ | N/A (in Postgres) |
| Scalability | Excellent | Excellent | Good | Limited |
| Ease of Use | Excellent | Good | Medium | Excellent |
| Cost | $70-700/mo | $25-500/mo | Self-host | Free (included) |
| Latency | <50ms | <100ms | <100ms | <200ms |
| Integration | Simple API | GraphQL | SDK | SQL |

**Why Pinecone?**
- **Managed**: No infrastructure management
- **Performance**: Sub-50ms latency
- **Simple API**: RESTful, easy to integrate
- **Reliability**: 99.9% uptime SLA
- **Documentation**: Excellent docs and examples

**Why Not Self-Hosted (Milvus, Qdrant)?**
- ❌ Infrastructure management burden
- ❌ Need to handle scaling, backups
- ❌ Higher operational complexity

**Why Not pgvector (PostgreSQL extension)?**
- ❌ Limited scale (not optimized for millions of vectors)
- ❌ Slower queries (not specialized)
- ✅ Would work for small scale (considered for Phase 1)

### Cost Analysis

**Pinecone Pricing**:
- Starter: $70/month (1M vectors, 100 queries/sec)
- Standard: $280/month (5M vectors, 300 queries/sec)
- Enterprise: $700+/month (unlimited)

**Our Usage** (per family of 4, 2 years of data):
- ~5,000 event vectors
- ~1,000 task vectors
- ~10,000 conversation vectors
- **Total per family**: ~16,000 vectors

**For 1,000 families**: 16M vectors → **Standard plan ($280/month)**

**Alternative with pgvector**: $0/month (included in PostgreSQL)

**Decision**: Start with **Pinecone Starter** ($70/month), migrate to Standard as we grow.

### Embedding Strategy

**Model**: OpenAI `text-embedding-3-small` (1536 dimensions)
- **Cost**: $0.02 per 1M tokens (~$5/month for all embeddings)
- **Quality**: Excellent for semantic search
- **Speed**: Fast embedding generation

### Trade-offs Accepted

- **Cost**: $70/month for managed service
  - **Mitigation**: Can switch to pgvector if budget is tight
- **Vendor Lock-in**: Pinecone-specific
  - **Mitigation**: Standard vector search API (easy to migrate)

### Consequences

- ✅ Powerful semantic search capabilities
- ✅ No infrastructure management
- ✅ Excellent performance
- ⚠️ Additional monthly cost ($70-280)
- ⚠️ Vendor dependency

---

## ADR-011: Whisper for Speech-to-Text

**Status**: ✅ Accepted

**Date**: 2025-11-10

### Context

Voice commands are a core feature. Need accurate speech-to-text (STT) for voice mode.

### Decision

**We chose OpenAI Whisper (via API).**

### Rationale

**Whisper Advantages**:
- **Accuracy**: Industry-leading accuracy (95%+ for clear speech)
- **Multi-Language**: Supports 99 languages (future expansion)
- **Robust**: Handles background noise, accents well
- **Affordable**: $0.006 per minute of audio
- **Simple API**: Single endpoint, easy integration

**Alternatives Considered**:

| Provider | Accuracy | Cost | Latency | Winner |
|----------|----------|------|---------|--------|
| Whisper API | 95% | $0.006/min | ~3s | ⭐ |
| Google Cloud STT | 92% | $0.016/min | ~2s | |
| Azure Speech | 93% | $0.015/min | ~2s | |
| AWS Transcribe | 90% | $0.024/min | ~4s | |
| Web Speech API | 85% | Free | ~1s | ❌ (Privacy) |

**Why Not Web Speech API?**
- ❌ Audio sent to Google servers (privacy concern)
- ❌ Lower accuracy
- ❌ Chrome-only (limited browser support)
- ✅ Free and real-time

**Why Not Self-Hosted Whisper?**
- ❌ Requires GPU infrastructure ($100-500/month)
- ❌ Maintenance overhead
- ❌ Slower than API (unless using large GPU)
- ✅ One-time cost, full control

### Cost Analysis

**Usage Estimate** (per family/month):
- 20 voice commands/day
- 30 seconds average per command
- 20 * 30 * 30 days = 18,000 seconds = **300 minutes/month**
- Cost: 300 * $0.006 = **$1.80/month per family**

**For 1,000 families**: $1,800/month

**Self-Hosted Alternative**:
- GPU instance (g4dn.xlarge): $312/month
- Break-even: ~200 families
- **Decision**: Use API initially, self-host if we reach 500+ families

### Fallback Strategy

1. **Primary**: Whisper API
2. **Fallback**: Google Cloud STT (if Whisper is down)
3. **Final Fallback**: Web Speech API (last resort)

### Trade-offs Accepted

- **Latency**: 3-second STT latency (acceptable for non-real-time commands)
- **Cost**: Ongoing per-minute cost (predictable, scales with usage)

### Consequences

- ✅ Excellent accuracy for voice commands
- ✅ Simple integration
- ✅ Predictable costs
- ⚠️ 3-second latency (acceptable)
- ⚠️ Ongoing API costs (consider self-hosting at scale)

---

## ADR-012: SQS vs Kafka for Message Queue

**Status**: ✅ Accepted

**Date**: 2025-11-10

### Context

Need message queue for:
- Background job processing (image OCR, reminder scheduling)
- Asynchronous tasks
- Decoupling services

### Decision

**We chose AWS SQS (Simple Queue Service).**

### Rationale

**SQS Advantages**:
- **Managed**: No infrastructure to maintain
- **Scalable**: Unlimited throughput and queues
- **Reliable**: Messages stored redundantly
- **Cost-Effective**: $0.40 per 1M requests (after free tier)
- **Dead Letter Queue**: Built-in failed message handling
- **Integration**: Native integration with Lambda, ECS

**Kafka Advantages**:
- ✅ Higher throughput (millions of messages/sec)
- ✅ Event streaming (replay messages)
- ✅ Complex routing (topics, partitions)
- ❌ **Operational Complexity**: Requires managing Kafka cluster
- ❌ **Cost**: Minimum 3-node cluster ($300-1,000/month)
- ❌ **Overkill**: Our throughput is < 10,000 messages/day

### Use Case Analysis

**Our Message Queue Needs**:
- Reminder scheduling: ~1,000 messages/day
- Image processing: ~50 messages/day
- Calendar syncs: ~500 messages/day
- **Total**: ~1,500 messages/day

**SQS vs Kafka for Our Scale**:

| Metric | SQS | Kafka | Winner |
|--------|-----|-------|--------|
| Throughput Needed | 1,500/day | 1,500/day | Tie |
| Max Throughput | Unlimited | 100K+/sec | Kafka |
| Cost (our scale) | ~$1/month | ~$300/month | SQS ⭐ |
| Operational Effort | Zero | High | SQS ⭐ |
| Message Replay | No | Yes | Kafka |
| Setup Time | Minutes | Days | SQS ⭐ |

**Conclusion**: SQS is 300x cheaper and infinitely simpler for our needs.

### Trade-offs Accepted

- **No Event Replay**: SQS deletes messages after processing
  - **Not a problem**: We don't need event sourcing for job queues
- **Limited Ordering**: FIFO queues have throughput limits
  - **Not a problem**: Most of our jobs are independent

### When to Reconsider Kafka

Switch to Kafka if:
1. **Throughput > 100K messages/day** (SQS still works, but Kafka more cost-effective)
2. **Event Sourcing Needed**: Need to replay events
3. **Real-Time Streaming**: Need complex stream processing

### Cost Comparison (1,000 families)

**SQS**:
- 1,500 messages/day * 30 days = 45,000 messages/month
- Cost: 45K / 1M * $0.40 = **$0.02/month** (negligible)

**Kafka (Managed - MSK)**:
- kafka.m5.large (3 brokers): $300/month
- Storage: $50/month
- **Total**: **$350/month**

**Savings with SQS**: **$350/month** ✅

### Consequences

- ✅ Minimal cost and operational overhead
- ✅ Reliable message processing
- ✅ Simple to implement and debug
- ⚠️ No event replay (acceptable for our use case)
- ⚠️ Need to reconsider if we need streaming analytics (Phase 3)

---

## ADR-013: Blue/Green Deployment Strategy

**Status**: ✅ Accepted

**Date**: 2025-11-10

### Context

Need deployment strategy that allows:
- Zero-downtime deployments
- Quick rollback if issues arise
- Testing in production-like environment

### Decision

**We chose Blue/Green Deployment with ECS.**

### Rationale

**Blue/Green Deployment**:
- **Blue Environment**: Current production (running v1.0)
- **Green Environment**: New version (running v1.1)
- **Deployment Process**:
  1. Deploy v1.1 to green environment
  2. Run smoke tests on green
  3. Switch ALB traffic from blue to green
  4. Monitor for 5-10 minutes
  5. If successful, shut down blue
  6. If issues, instantly switch back to blue (rollback)

**Advantages**:
- **Zero Downtime**: Switch happens in seconds
- **Instant Rollback**: Just switch ALB target group back
- **Testing in Production**: Can test green before switching traffic
- **Gradual Migration**: Can route 10% traffic to green first (canary)

**Alternatives Considered**:

1. **Rolling Deployment**: Update instances one by one
   - ❌ Slower rollback (need to redeploy old version)
   - ❌ Partial deployment state (some instances old, some new)
   - ✅ Simpler (ECS default)

2. **Canary Deployment**: Gradually increase traffic to new version
   - ✅ Lower risk (detect issues with small traffic %)
   - ❌ More complex to implement
   - ✅ **Can combine with blue/green** (route 10% to green first)

3. **Recreate**: Shut down old, start new
   - ❌ Downtime during deployment (unacceptable)
   - ✅ Simplest

### Implementation with ECS

```yaml
# Blue service
service_name: couplecal-api-blue
target_group: blue-tg
desired_count: 4

# Green service
service_name: couplecal-api-green
target_group: green-tg
desired_count: 0  # Initially off

# Deployment steps
1. Update green service to desired_count: 4
2. Wait for health checks
3. Run smoke tests against green-tg
4. Switch ALB listener from blue-tg to green-tg
5. Monitor for 5 minutes
6. Scale down blue to 0
```

### Canary Deployment (Hybrid)

For high-risk deployments:
```yaml
1. Deploy to green
2. Route 10% traffic to green (ALB weighted target groups)
3. Monitor metrics for 10 minutes
4. If no errors, increase to 50%
5. Monitor 10 more minutes
6. If no errors, switch 100% to green
7. Shutdown blue
```

### Trade-offs Accepted

- **Resource Cost**: Running two environments during deployment
  - **Duration**: Only 10-15 minutes per deployment
  - **Cost**: ~$0.50 per deployment (negligible)
- **Complexity**: Need to manage two ECS services
  - **Mitigation**: Automate with CI/CD scripts

### Consequences

- ✅ Zero-downtime deployments
- ✅ Instant rollback capability
- ✅ Production testing before switching
- ✅ User confidence in deployments
- ⚠️ Temporary 2x resource usage (10-15 minutes)
- ⚠️ More complex CI/CD pipeline

---

## ADR-014: Prisma ORM vs Raw SQL

**Status**: ✅ Accepted

**Date**: 2025-11-10

### Context

Need to decide on database access layer for Node.js services.

### Decision

**We chose Prisma ORM with raw SQL for complex queries.**

### Rationale

**Prisma Advantages**:
- **Type Safety**: Generated TypeScript types from schema
- **Migrations**: Automatic migration generation
- **Developer Experience**: Excellent autocomplete, error messages
- **Query Builder**: Intuitive API for common queries
- **Relations**: Easy to query nested relations

```typescript
// Prisma example
const event = await prisma.event.findUnique({
  where: { id: eventId },
  include: {
    attendees: {
      include: {
        user: true
      }
    },
    reminders: true
  }
});
```

**Raw SQL Advantages**:
- ✅ **Performance**: Optimized queries for complex joins
- ✅ **Flexibility**: Can use any PostgreSQL feature
- ✅ **Learning**: Team learns SQL (transferable skill)
- ❌ **No Type Safety**: Manual type definitions
- ❌ **Migration Management**: Manual migration scripts

### Hybrid Approach

**Use Prisma for**:
- CRUD operations (80% of queries)
- Simple relations
- Migrations
- Type generation

**Use Raw SQL for**:
- Complex analytics queries
- Performance-critical queries
- PostgreSQL-specific features (window functions, CTEs)

```typescript
// Raw SQL for complex query
const results = await prisma.$queryRaw`
  SELECT
    e.title,
    COUNT(DISTINCT ea.user_id) as attendee_count,
    AVG(r.confidence_score) as avg_confidence
  FROM events e
  LEFT JOIN event_attendees ea ON e.id = ea.event_id
  LEFT JOIN reminders r ON e.id = r.event_id
  WHERE e.family_id = ${familyId}
    AND e.start_time BETWEEN ${startDate} AND ${endDate}
  GROUP BY e.id
  HAVING COUNT(DISTINCT ea.user_id) > 1
`;
```

### Alternatives Considered

1. **TypeORM**: Another popular ORM
   - ❌ Less TypeScript-native than Prisma
   - ❌ Weaker migration tooling
   - ✅ More similar to traditional ORMs

2. **Sequelize**: Mature ORM
   - ❌ JavaScript-first (weaker TypeScript support)
   - ❌ Older codebase, legacy patterns

3. **Knex.js**: Query builder
   - ✅ More flexible than ORM
   - ❌ No automatic type generation
   - ❌ Need to write more boilerplate

4. **Raw SQL only**: No ORM
   - ✅ Maximum control and performance
   - ❌ Lot of boilerplate
   - ❌ No type safety
   - ❌ Manual migration management

### Trade-offs Accepted

- **Abstraction Leak**: Prisma can generate inefficient queries
  - **Mitigation**: Monitor query performance, use raw SQL when needed
- **Learning Curve**: Team needs to learn Prisma-specific patterns
  - **Acceptable**: Good documentation and community support

### Consequences

- ✅ Type-safe database access (catch errors at compile-time)
- ✅ Faster development for CRUD operations
- ✅ Automatic migrations
- ✅ Excellent developer experience
- ⚠️ Need to monitor generated SQL for performance
- ⚠️ Occasional need for raw SQL (acceptable)

---

## ADR-015: CloudFlare CDN vs AWS CloudFront

**Status**: ✅ Accepted

**Date**: 2025-11-10

### Context

Need CDN for:
- Serving static assets (JS, CSS, images)
- DDoS protection
- SSL/TLS termination
- Web Application Firewall (WAF)

### Decision

**We chose CloudFlare CDN.**

### Rationale

**CloudFlare Advantages**:
- **Cost**: Free tier (or $20/month for Pro features)
- **DDoS Protection**: Unlimited DDoS mitigation (included)
- **WAF**: Web Application Firewall (included in Pro)
- **Global Network**: 285+ cities, excellent global coverage
- **Analytics**: Real-time analytics dashboard
- **Ease of Use**: Simple DNS-based setup
- **Automatic HTTPS**: Free SSL/TLS certificates

**CloudFront Advantages**:
- ✅ **AWS Integration**: Native integration with S3, ALB, Lambda@Edge
- ✅ **Lambda@Edge**: Run code at edge locations
- ✅ **No DNS Change**: Can use with existing DNS
- ❌ **Cost**: $0.085/GB (more expensive than CloudFlare)
- ❌ **DDoS Protection**: Requires AWS Shield ($3,000/month for Advanced)
- ❌ **Setup Complexity**: More complex configuration

### Cost Comparison (1TB data transfer/month)

| Provider | Data Transfer | DDoS Protection | WAF | Total |
|----------|---------------|-----------------|-----|-------|
| CloudFlare Free | $0 | $0 | ❌ | **$0/month** |
| CloudFlare Pro | $0 | $0 | $20 | **$20/month** |
| CloudFront | $85 | ❌ | $50 | **$135/month** |
| CloudFront + Shield | $85 | $3,000 | $50 | **$3,135/month** |

**Winner**: CloudFlare Pro saves **$115/month** minimum.

### Feature Comparison

| Feature | CloudFlare | CloudFront | Winner |
|---------|------------|------------|--------|
| DDoS Protection | ✅ Unlimited | ❌ (needs Shield) | CloudFlare |
| WAF | ✅ $20/mo | $50/mo | CloudFlare |
| Caching | ✅ | ✅ | Tie |
| Global PoPs | 285+ | 450+ | CloudFront |
| Setup | DNS change | AWS config | CloudFlare |
| Analytics | ✅ Real-time | ✅ Delayed | CloudFlare |
| Cost | $0-20/mo | $85+/mo | CloudFlare |

### Trade-offs Accepted

- **DNS Change Required**: Must change nameservers to CloudFlare
  - **Impact**: One-time change, no ongoing maintenance
- **Less AWS Integration**: Not native AWS service
  - **Mitigation**: Still works perfectly with ALB/S3

### CloudFlare Pro Features We Use

1. **WAF**: Protection against OWASP top 10 vulnerabilities
2. **Rate Limiting**: Prevent API abuse
3. **Image Optimization**: Automatic WebP conversion
4. **Analytics**: Real-time traffic and security insights
5. **DDoS Protection**: Unlimited bandwidth for DDoS attacks

### Consequences

- ✅ Significant cost savings ($115+/month)
- ✅ DDoS protection included
- ✅ Simple setup and management
- ✅ Excellent global performance
- ⚠️ Vendor lock-in (DNS at CloudFlare)
- ⚠️ One-time DNS migration effort

---

## Summary of Key Trade-offs

| Decision | Choice | Main Trade-off | Mitigation |
|----------|--------|----------------|------------|
| AI Architecture | Multi-Agent | Complexity | Robust orchestration layer |
| Backend | Microservices | Operational overhead | AWS managed services (ECS) |
| Database | PostgreSQL | Scaling complexity | Read replicas + caching |
| Compute | ECS Fargate | AWS lock-in | Acceptable for simplicity |
| LLM Strategy | Multi-provider | Cost | Only pay for fallbacks when used |
| Frontend | Next.js | Bundle size | Code splitting, lazy loading |
| Cache | Redis | Cost ($150/mo extra) | Worth it for features |
| Auth | JWT | Can't revoke access tokens | Short 15-min expiration |
| API | REST + GraphQL | Dual maintenance | GraphQL wraps REST services |
| Vector DB | Pinecone | Cost ($70/mo) | Can switch to pgvector if needed |
| STT | Whisper | 3s latency | Acceptable for non-real-time |
| Queue | SQS | No event replay | Not needed for job queues |
| Deployment | Blue/Green | 2x resources temporarily | Only 10-15 min per deploy |
| ORM | Prisma | Potential inefficiency | Monitor queries, use raw SQL when needed |
| CDN | CloudFlare | DNS lock-in | Worth it for cost savings |

---

## Conclusion

These architectural decisions prioritize:
1. **Reliability**: Multi-provider fallbacks, microservices isolation
2. **Cost Efficiency**: Right-sized solutions, managed services
3. **Developer Experience**: Modern tooling, type safety
4. **Scalability**: Horizontal scaling, stateless services
5. **Security**: Multiple layers (WAF, auth, encryption)

The architecture is production-ready, cost-optimized, and designed for growth from 100 families to 100,000 families without major rewrites.
