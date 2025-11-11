# CoupleCal: Technology Stack and Justification

## Overview

This document provides a comprehensive breakdown of the technology stack for CoupleCal, including specific versions, justifications, and production readiness considerations.

---

## Technology Stack Overview

```mermaid
graph TB
    subgraph "Frontend Stack"
        NEXT[Next.js 14<br/>React 18]
        TAILWIND[TailwindCSS 3.x]
        SHADCN[shadcn/ui]
        TYPESCRIPT_FE[TypeScript 5.x]
    end

    subgraph "Backend Stack"
        NODE[Node.js 20 LTS]
        EXPRESS[Express.js 4.x]
        TYPESCRIPT_BE[TypeScript 5.x]
        PRISMA[Prisma 5.x]
    end

    subgraph "AI/ML Stack"
        OPENAI[OpenAI API]
        ANTHROPIC[Claude API]
        GEMINI[Google Gemini]
        WHISPER[Whisper API]
        LLAMA[Llama 3.1 70B]
        PYTORCH[PyTorch 2.x]
    end

    subgraph "Database Stack"
        POSTGRES[PostgreSQL 15.4]
        REDIS[Redis 7.x]
        PINECONE[Pinecone Vector DB]
        S3[AWS S3]
    end

    subgraph "Infrastructure Stack"
        ECS[AWS ECS Fargate]
        RDS[AWS RDS]
        ELASTICACHE[AWS ElastiCache]
        LAMBDA[AWS Lambda]
        SQS[AWS SQS]
        ALB[AWS ALB]
        CLOUDWATCH[AWS CloudWatch]
    end

    subgraph "DevOps Stack"
        GITHUB[GitHub]
        GHA[GitHub Actions]
        DOCKER[Docker]
        TERRAFORM[Terraform]
    end

    NEXT --> NODE
    NODE --> PRISMA
    PRISMA --> POSTGRES
    NODE --> REDIS
    NODE --> OPENAI
    NODE --> SQS
    SQS --> LAMBDA
    LAMBDA --> PYTORCH
```

---

## Frontend Technology Stack

### 1. Next.js 14 (React 18)

**Version**: 14.2.x (App Router)

**Justification**:
- **Server Components**: Reduce client-side JavaScript, improve performance
- **Streaming SSR**: Faster Time to First Byte (TTFB)
- **Image Optimization**: Automatic image optimization for calendar photos
- **API Routes**: Backend-for-frontend (BFF) pattern
- **TypeScript**: First-class TypeScript support
- **Turbopack**: Faster development builds

**Configuration**:
```javascript
// next.config.js
module.exports = {
  experimental: {
    serverActions: true,
    serverComponentsExternalPackages: ['prisma']
  },
  images: {
    domains: ['couplecal-images.s3.amazonaws.com'],
    formats: ['image/avif', 'image/webp']
  },
  compiler: {
    removeConsole: process.env.NODE_ENV === 'production'
  }
}
```

**Alternatives Rejected**:
- **Create React App**: No SSR, deprecated
- **Vite + React**: Good, but no built-in SSR
- **Remix**: Too new, smaller ecosystem

---

### 2. TailwindCSS 3.x + shadcn/ui

**Version**: TailwindCSS 3.4.x

**Justification**:
- **Utility-First**: Rapid UI development
- **Customization**: Easy to create elegant, branded design
- **Performance**: Purges unused CSS (small bundle size)
- **Dark Mode**: Built-in dark mode support (future feature)
- **Responsive**: Mobile-first responsive design

**shadcn/ui**:
- Unstyled, accessible components (Radix UI)
- Full customization control
- Copy-paste components (no npm dependency bloat)
- Built with TailwindCSS

**Configuration**:
```javascript
// tailwind.config.js
module.exports = {
  content: [
    './pages/**/*.{js,ts,jsx,tsx,mdx}',
    './components/**/*.{js,ts,jsx,tsx,mdx}',
    './app/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  theme: {
    extend: {
      colors: {
        primary: '#4F46E5',    // Indigo
        secondary: '#06B6D4',  // Cyan
        accent: '#F59E0B',     // Amber
      },
      fontFamily: {
        sans: ['Inter', 'sans-serif'],
      }
    }
  },
  plugins: [
    require('@tailwindcss/forms'),
    require('@tailwindcss/typography'),
  ]
}
```

**Alternatives Rejected**:
- **Material-UI**: Too opinionated, hard to customize
- **Ant Design**: Enterprise-focused, heavy
- **Chakra UI**: Good, but less momentum than Tailwind

---

### 3. TypeScript 5.x

**Version**: 5.3.x

**Justification**:
- **Type Safety**: Catch errors at compile-time
- **IntelliSense**: Better autocomplete and documentation
- **Refactoring**: Safe refactoring with confidence
- **Team Collaboration**: Self-documenting code
- **Prisma Integration**: Seamless type generation from database schema

**tsconfig.json**:
```json
{
  "compilerOptions": {
    "target": "ES2022",
    "lib": ["ES2022", "DOM", "DOM.Iterable"],
    "jsx": "preserve",
    "module": "ESNext",
    "moduleResolution": "bundler",
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "paths": {
      "@/*": ["./src/*"]
    }
  }
}
```

---

### 4. Additional Frontend Libraries

| Library | Version | Purpose | Justification |
|---------|---------|---------|---------------|
| **React Hook Form** | 7.x | Form management | Best performance, minimal re-renders |
| **Zod** | 3.x | Validation | Type-safe validation, integrates with React Hook Form |
| **TanStack Query** | 5.x | Data fetching | Caching, optimistic updates, background refetching |
| **date-fns** | 3.x | Date manipulation | Lightweight, tree-shakeable, better than moment.js |
| **Recharts** | 2.x | Charts/graphs | Simple, React-native, customizable |
| **Zustand** | 4.x | State management | Lightweight, simple API (for global state) |
| **Web Speech API** | Native | Voice input | Browser-native, no external dependency |

---

## Backend Technology Stack

### 1. Node.js 20 LTS

**Version**: 20.11.x (LTS - Long Term Support)

**Justification**:
- **LTS**: Stable, supported until April 2026
- **Performance**: V8 engine optimizations, faster than Node 18
- **ES Modules**: Native ESM support
- **Async/Await**: Clean async code
- **Large Ecosystem**: npm has 2M+ packages
- **Shared Language**: Same language as frontend (TypeScript)

**Alternatives Rejected**:
- **Python (Django/FastAPI)**: Excellent for AI, but slower for API-heavy workloads
- **Go**: Faster, but smaller ecosystem, harder to hire
- **Java (Spring Boot)**: Enterprise-grade, but verbose, slower development

---

### 2. Express.js 4.x

**Version**: 4.18.x

**Justification**:
- **Mature**: Battle-tested, 10+ years of production use
- **Middleware Ecosystem**: Huge middleware library
- **Flexibility**: Un-opinionated, fits microservices
- **Performance**: Lightweight, fast request handling
- **Team Familiarity**: Most Node.js developers know Express

**Alternatives Considered**:
- **Fastify**: Faster (2x), but smaller ecosystem
- **NestJS**: TypeScript-first, more structured, but opinionated (good for large teams)
- **Koa**: Cleaner, but less middleware support

**Decision**: Stick with **Express** for maturity and ecosystem. Consider **Fastify** for high-throughput services (voice, image).

---

### 3. Prisma ORM 5.x

**Version**: 5.9.x

**Justification**:
- **Type Safety**: Auto-generated TypeScript types
- **Migrations**: Declarative migrations from schema
- **Developer Experience**: Excellent IDE support
- **Query Performance**: Optimized query generation
- **Relations**: Easy nested queries

**Prisma Schema Example**:
```prisma
datasource db {
  provider = "postgresql"
  url      = env("DATABASE_URL")
}

generator client {
  provider = "prisma-client-js"
  previewFeatures = ["fullTextSearch", "jsonProtocol"]
}

model Event {
  id          String   @id @default(uuid())
  familyId    String
  title       String
  startTime   DateTime
  endTime     DateTime
  createdAt   DateTime @default(now())
  updatedAt   DateTime @updatedAt

  family      Family   @relation(fields: [familyId], references: [id])
  attendees   EventAttendee[]
  reminders   Reminder[]

  @@index([familyId, startTime])
  @@map("events")
}
```

---

### 4. API Middleware Stack

| Middleware | Version | Purpose |
|------------|---------|---------|
| **helmet** | 7.x | Security headers |
| **cors** | 2.x | CORS handling |
| **express-rate-limit** | 7.x | Rate limiting |
| **morgan** | 1.x | HTTP logging |
| **compression** | 1.x | Response compression |
| **express-validator** | 7.x | Input validation |

---

## AI/ML Technology Stack

### 1. LLM Providers

**Primary: OpenAI GPT-4 Turbo**
- **Model**: `gpt-4-turbo-2024-04-09`
- **Context**: 128K tokens
- **Cost**: $10/1M input, $30/1M output
- **Use Cases**: All AI tasks (primary)

**Fallback 1: Anthropic Claude 3.5 Sonnet**
- **Model**: `claude-3-5-sonnet-20241022`
- **Context**: 200K tokens
- **Cost**: $3/1M input, $15/1M output
- **Use Cases**: Fallback for all tasks

**Fallback 2: Google Gemini Pro**
- **Model**: `gemini-pro`
- **Context**: 32K tokens
- **Cost**: $0.50/1M input, $1.50/1M output
- **Use Cases**: Cost-effective fallback

**Fallback 3: Local LLM (Llama 3.1 70B)**
- **Model**: `meta-llama/Llama-3.1-70B-Instruct`
- **Deployment**: AWS Lambda (large memory) or SageMaker
- **Cost**: GPU compute only (~$100/month for occasional use)
- **Use Cases**: Final fallback when all APIs fail

---

### 2. Speech-to-Text

**OpenAI Whisper API**
- **Model**: `whisper-1`
- **Languages**: 99 languages
- **Cost**: $0.006/minute
- **Accuracy**: 95%+ for clear speech

**Fallback: Google Cloud Speech-to-Text**
- **Cost**: $0.016/minute
- **Use Case**: If Whisper API fails

---

### 3. Computer Vision (OCR)

**Primary: GPT-4 Vision**
- **Model**: `gpt-4-vision-preview`
- **Use Case**: Calendar image interpretation
- **Cost**: ~$0.01 per image (depending on resolution)

**OCR Preprocessing**:
- **Tesseract OCR 5.x**: Open-source OCR for text extraction
- **Azure Computer Vision**: Cloud OCR (fallback)

**Image Processing**:
- **OpenCV**: Image preprocessing (deskew, denoise, enhance)
- **Pillow (PIL)**: Python image library

---

### 4. Vector Embeddings

**OpenAI text-embedding-3-small**
- **Dimensions**: 1536
- **Cost**: $0.02/1M tokens (~$5/month for all embeddings)
- **Quality**: Excellent for semantic search

---

### 5. AI Framework Stack

| Library | Version | Purpose |
|---------|---------|---------|
| **LangChain** | 0.1.x | LLM orchestration, prompt management |
| **PyTorch** | 2.x | Local LLM inference |
| **Transformers (Hugging Face)** | 4.x | Model loading for local LLM |
| **OpenCV** | 4.x | Image preprocessing |
| **Tesseract** | 5.x | OCR |

---

## Database Technology Stack

### 1. PostgreSQL 15.4 (AWS RDS)

**Version**: 15.4

**Instance**: `db.r6g.xlarge` (4 vCPU, 32 GB RAM)

**Configuration**:
```sql
-- Performance tuning
shared_buffers = 8GB
effective_cache_size = 24GB
maintenance_work_mem = 2GB
checkpoint_completion_target = 0.9
wal_buffers = 16MB
default_statistics_target = 100
random_page_cost = 1.1  -- SSD
effective_io_concurrency = 200

-- Connection pooling (PgBouncer)
max_connections = 200
```

**Extensions**:
- **pg_trgm**: Fuzzy text search
- **uuid-ossp**: UUID generation
- **pg_stat_statements**: Query performance monitoring

---

### 2. Redis 7.x (AWS ElastiCache)

**Version**: 7.0.7

**Node Type**: `cache.r6g.large` (2 vCPU, 13 GB RAM)

**Cluster Configuration**:
- **Cluster Mode**: Enabled (3 shards, 2 replicas each)
- **Persistence**: AOF (Append-Only File) enabled
- **Eviction Policy**: `allkeys-lru`

**Use Cases**:
1. **Caching**: LLM responses, user sessions
2. **Job Queue**: Reminder scheduling (sorted sets)
3. **Rate Limiting**: Per-user request tracking
4. **Pub/Sub**: WebSocket server coordination

---

### 3. Pinecone Vector Database

**Plan**: Starter ($70/month)

**Configuration**:
- **Index**: 1536 dimensions (OpenAI embeddings)
- **Metric**: Cosine similarity
- **Capacity**: 1M vectors
- **Queries**: 100 QPS

**Use Cases**:
- Semantic search for events
- Context retrieval for LLM prompts
- Pattern detection

---

### 4. AWS S3

**Bucket Configuration**:
```yaml
bucket_name: couplecal-images-prod
region: us-east-1
versioning: enabled
encryption: AES-256
lifecycle_rules:
  - transition_to_glacier: 180 days
  - expire_after: 730 days
cors:
  allowed_origins: ["https://app.couplecal.com"]
  allowed_methods: ["GET", "PUT", "POST"]
  max_age_seconds: 3600
```

---

## Infrastructure Technology Stack

### 1. AWS Services

| Service | Configuration | Purpose |
|---------|---------------|---------|
| **ECS Fargate** | 0.5-2 vCPU, 1-4GB RAM | Container orchestration |
| **RDS PostgreSQL** | db.r6g.xlarge, Multi-AZ | Primary database |
| **ElastiCache Redis** | cache.r6g.large, cluster | Caching, queues |
| **Lambda** | Python 3.11, 3GB RAM | AI orchestration |
| **SQS** | Standard queues | Background jobs |
| **ALB** | Application Load Balancer | Load balancing |
| **CloudWatch** | Logs, metrics, alarms | Monitoring |
| **X-Ray** | Distributed tracing | Performance debugging |
| **Secrets Manager** | Encrypted secrets | Credentials management |
| **ECR** | Container registry | Docker images |
| **Route 53** | DNS management | Domain routing |

---

### 2. DevOps Tools

| Tool | Version | Purpose |
|------|---------|---------|
| **Docker** | 24.x | Containerization |
| **Docker Compose** | 2.x | Local development |
| **Terraform** | 1.6.x | Infrastructure as Code |
| **GitHub Actions** | N/A | CI/CD pipeline |
| **Snyk** | N/A | Security scanning |
| **Trivy** | N/A | Container vulnerability scanning |
| **Codecov** | N/A | Code coverage reporting |

---

### 3. Monitoring & Observability

| Tool | Purpose | Cost |
|------|---------|------|
| **AWS CloudWatch** | Logs, metrics, dashboards | $50/month |
| **AWS X-Ray** | Distributed tracing | Included |
| **Sentry** | Error tracking | $26/month (Team plan) |
| **Datadog** (optional) | Advanced APM | $31/host/month |

---

## External Integrations

### 1. Calendar Integrations

| Integration | API | Purpose |
|-------------|-----|---------|
| **Google Calendar** | Google Calendar API v3 | Two-way sync |
| **Microsoft Outlook** | Microsoft Graph API | Two-way sync (future) |

---

### 2. Smart Speaker Integrations

| Integration | SDK/API | Purpose |
|-------------|---------|---------|
| **Alexa Skills** | Alexa Skills Kit | Voice reminders |
| **Google Home** | Google Assistant API | Voice reminders |

---

### 3. Communication Integrations

| Integration | API | Purpose |
|-------------|-----|---------|
| **Twilio** | Twilio API | SMS notifications |
| **Firebase Cloud Messaging** | FCM API | Push notifications |
| **SendGrid** | SendGrid API | Email notifications |

---

## Development Tools

| Tool | Version | Purpose |
|------|---------|---------|
| **VSCode** | Latest | Primary IDE |
| **ESLint** | 8.x | Linting |
| **Prettier** | 3.x | Code formatting |
| **Husky** | 8.x | Git hooks |
| **Jest** | 29.x | Unit testing |
| **Playwright** | 1.x | E2E testing |
| **Postman** | Latest | API testing |

---

## Package.json (Backend)

```json
{
  "name": "couplecal-api",
  "version": "1.0.0",
  "type": "module",
  "engines": {
    "node": ">=20.11.0",
    "npm": ">=10.0.0"
  },
  "dependencies": {
    "express": "^4.18.2",
    "prisma": "^5.9.0",
    "@prisma/client": "^5.9.0",
    "ioredis": "^5.3.2",
    "openai": "^4.28.0",
    "@anthropic-ai/sdk": "^0.17.0",
    "langchain": "^0.1.20",
    "zod": "^3.22.4",
    "helmet": "^7.1.0",
    "cors": "^2.8.5",
    "express-rate-limit": "^7.1.5",
    "jsonwebtoken": "^9.0.2",
    "bcrypt": "^5.1.1",
    "winston": "^3.11.0",
    "aws-sdk": "^2.1540.0"
  },
  "devDependencies": {
    "@types/node": "^20.11.0",
    "@types/express": "^4.17.21",
    "typescript": "^5.3.3",
    "tsx": "^4.7.0",
    "eslint": "^8.56.0",
    "prettier": "^3.2.4",
    "jest": "^29.7.0",
    "@types/jest": "^29.5.11"
  },
  "scripts": {
    "dev": "tsx watch src/index.ts",
    "build": "tsc",
    "start": "node dist/index.js",
    "test": "jest",
    "lint": "eslint . --ext .ts",
    "format": "prettier --write .",
    "db:migrate": "prisma migrate deploy",
    "db:seed": "tsx prisma/seed.ts"
  }
}
```

---

## Package.json (Frontend)

```json
{
  "name": "couplecal-web",
  "version": "1.0.0",
  "engines": {
    "node": ">=20.11.0"
  },
  "dependencies": {
    "next": "^14.2.0",
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "typescript": "^5.3.3",
    "tailwindcss": "^3.4.1",
    "@tanstack/react-query": "^5.24.1",
    "react-hook-form": "^7.50.0",
    "zod": "^3.22.4",
    "date-fns": "^3.3.1",
    "zustand": "^4.5.0",
    "recharts": "^2.12.0"
  },
  "devDependencies": {
    "@types/node": "^20.11.0",
    "@types/react": "^18.2.55",
    "eslint": "^8.56.0",
    "eslint-config-next": "^14.2.0",
    "prettier": "^3.2.4",
    "@playwright/test": "^1.41.2"
  },
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start",
    "lint": "next lint",
    "test": "playwright test"
  }
}
```

---

## Version Control & Branching Strategy

**Git Flow**:
```
main           (production)
  ├── develop  (staging)
      ├── feature/voice-commands
      ├── feature/image-ocr
      ├── bugfix/reminder-timing
```

**Branch Protection**:
- **main**: Requires PR approval, passing tests, no force push
- **develop**: Requires PR approval, passing tests

---

## Environment Variables

**Backend .env**:
```bash
# Database
DATABASE_URL="postgresql://user:pass@rds-endpoint:5432/couplecal"
REDIS_URL="redis://elasticache-endpoint:6379"

# AI/LLM
OPENAI_API_KEY="sk-..."
ANTHROPIC_API_KEY="sk-ant-..."
GOOGLE_AI_API_KEY="AI..."
PINECONE_API_KEY="..."
PINECONE_ENVIRONMENT="us-east1-gcp"

# AWS
AWS_REGION="us-east-1"
AWS_ACCESS_KEY_ID="..."
AWS_SECRET_ACCESS_KEY="..."
S3_BUCKET="couplecal-images-prod"

# Auth
JWT_SECRET="..."
JWT_REFRESH_SECRET="..."
JWT_EXPIRY="15m"
JWT_REFRESH_EXPIRY="7d"

# External Integrations
GOOGLE_CALENDAR_CLIENT_ID="..."
GOOGLE_CALENDAR_CLIENT_SECRET="..."
ALEXA_CLIENT_ID="..."
GOOGLE_HOME_CLIENT_ID="..."
TWILIO_ACCOUNT_SID="..."
TWILIO_AUTH_TOKEN="..."

# Monitoring
SENTRY_DSN="..."
```

---

## Technology Stack Summary

| Layer | Primary Technology | Fallback/Alternative |
|-------|-------------------|----------------------|
| **Frontend** | Next.js 14 + React 18 | - |
| **Backend** | Node.js 20 + Express | Fastify for high-throughput |
| **Language** | TypeScript 5.x | - |
| **Database** | PostgreSQL 15.4 | - |
| **Cache** | Redis 7.x | - |
| **Vector DB** | Pinecone | pgvector (future) |
| **ORM** | Prisma 5.x | Raw SQL for complex queries |
| **Primary LLM** | GPT-4 Turbo | Claude 3.5 → Gemini → Local |
| **STT** | Whisper API | Google Cloud STT |
| **OCR** | GPT-4 Vision + Tesseract | Azure Computer Vision |
| **Compute** | ECS Fargate | - |
| **Storage** | S3 | - |
| **Queue** | SQS | - |
| **Monitoring** | CloudWatch + X-Ray | Datadog (optional) |
| **CDN** | CloudFlare | CloudFront |
| **CI/CD** | GitHub Actions | - |
| **IaC** | Terraform | CloudFormation |

---

## Justification Summary

This technology stack was chosen based on:

1. **Production Readiness**: All technologies are battle-tested at scale
2. **Developer Experience**: Modern, well-documented tools
3. **Cost Efficiency**: Right-sized for startup budget (~$2,000/month)
4. **Scalability**: Can grow from 100 to 100,000 families
5. **Team Expertise**: Common technologies, easy to hire for
6. **Ecosystem**: Large ecosystems for troubleshooting and libraries
7. **AI-First**: Purpose-built for AI/LLM-heavy workloads
8. **Reliability**: Multiple fallbacks and high availability

The stack balances **cutting-edge AI capabilities** with **proven infrastructure** to deliver a production-grade, scalable system.
