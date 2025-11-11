# CoupleCal: Deployment and Infrastructure Architecture

## Overview

This document defines the production deployment architecture, infrastructure setup, CI/CD pipeline, and operational considerations for CoupleCal.

---

## Deployment Architecture

### High-Level Infrastructure

```mermaid
graph TB
    subgraph "Internet"
        USERS[Users/Devices]
    end

    subgraph "Edge Layer - CDN"
        CDN[CloudFlare CDN]
        WAF[Web Application Firewall]
    end

    subgraph "Cloud Provider - AWS"
        subgraph "Region: us-east-1"
            subgraph "Availability Zone 1"
                ALB1[Application Load Balancer]
                WEB1[Web App - ECS Fargate]
                API1[API Services - ECS Fargate]
                WORKER1[Background Workers - ECS]
            end

            subgraph "Availability Zone 2"
                ALB2[Application Load Balancer - Standby]
                WEB2[Web App - ECS Fargate]
                API2[API Services - ECS Fargate]
                WORKER2[Background Workers - ECS]
            end

            subgraph "Managed Services"
                RDS_PRIMARY[(RDS PostgreSQL<br/>Primary)]
                RDS_REPLICA[(RDS PostgreSQL<br/>Read Replica)]
                REDIS_CLUSTER[(ElastiCache Redis<br/>Cluster Mode)]
                S3[(S3 Bucket<br/>Images)]
                SQS[SQS Queue]
            end

            subgraph "AI/LLM Services"
                LAMBDA[Lambda Functions<br/>AI Orchestrator]
                BEDROCK[AWS Bedrock<br/>Local LLM Fallback]
            end

            subgraph "Monitoring & Logging"
                CW[CloudWatch]
                XRAY[X-Ray Tracing]
            end
        end

        subgraph "External Vector DB"
            PINECONE[Pinecone<br/>Managed]
        end
    end

    subgraph "External AI Services"
        OPENAI[OpenAI API]
        ANTHROPIC[Anthropic API]
        GOOGLE_AI[Google AI API]
    end

    subgraph "External Integrations"
        GCAL[Google Calendar]
        ALEXA_SERVICE[Alexa Skills]
        GHOME_SERVICE[Google Home Actions]
    end

    USERS --> CDN
    CDN --> WAF
    WAF --> ALB1
    WAF --> ALB2

    ALB1 --> WEB1
    ALB1 --> API1
    ALB2 --> WEB2
    ALB2 --> API2

    WEB1 --> API1
    WEB2 --> API2

    API1 --> RDS_PRIMARY
    API2 --> RDS_PRIMARY
    API1 --> RDS_REPLICA
    API2 --> RDS_REPLICA

    API1 --> REDIS_CLUSTER
    API2 --> REDIS_CLUSTER

    API1 --> S3
    API2 --> S3

    API1 --> SQS
    API2 --> SQS

    SQS --> WORKER1
    SQS --> WORKER2

    WORKER1 --> LAMBDA
    WORKER2 --> LAMBDA

    LAMBDA --> OPENAI
    LAMBDA --> ANTHROPIC
    LAMBDA --> GOOGLE_AI
    LAMBDA -.Fallback.-> BEDROCK

    WORKER1 --> PINECONE
    WORKER2 --> PINECONE

    API1 --> GCAL
    API1 --> ALEXA_SERVICE
    API1 --> GHOME_SERVICE

    API1 --> CW
    API2 --> CW
    WORKER1 --> CW
    WORKER2 --> CW
    LAMBDA --> XRAY
```

---

## Infrastructure Components

### 1. Frontend Deployment (Web UI)

**Technology**: Next.js deployed on AWS ECS Fargate

**Configuration**:
```yaml
# docker-compose.yml for frontend
services:
  web:
    build:
      context: ./frontend
      dockerfile: Dockerfile.prod
    ports:
      - "3000:3000"
    environment:
      - NODE_ENV=production
      - NEXT_PUBLIC_API_URL=https://api.couplecal.com
      - NEXT_PUBLIC_WS_URL=wss://api.couplecal.com/ws
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:3000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
    resources:
      limits:
        cpus: '1.0'
        memory: 2G
```

**Scaling Configuration**:
- **Minimum**: 2 tasks (one per AZ)
- **Maximum**: 10 tasks
- **Target CPU**: 70%
- **Target Memory**: 80%

**CDN Configuration**:
```yaml
# CloudFlare CDN settings
cache_rules:
  - pattern: "/_next/static/*"
    cache_ttl: 31536000  # 1 year
  - pattern: "/images/*"
    cache_ttl: 86400     # 1 day
  - pattern: "/api/*"
    cache_ttl: 0         # No cache for API calls
```

---

### 2. Backend API Services

**Technology**: Node.js/Express on AWS ECS Fargate

**Service Structure**:
```
backend/
├── calendar-service/      # Port 4001
├── task-service/          # Port 4002
├── notification-service/  # Port 4003
├── voice-service/         # Port 4004
├── image-service/         # Port 4005
├── user-service/          # Port 4006
└── api-gateway/           # Port 4000 (public)
```

**ECS Task Definition** (Example for Calendar Service):
```json
{
  "family": "couplecal-calendar-service",
  "networkMode": "awsvpc",
  "requiresCompatibilities": ["FARGATE"],
  "cpu": "512",
  "memory": "1024",
  "containerDefinitions": [
    {
      "name": "calendar-service",
      "image": "123456789.dkr.ecr.us-east-1.amazonaws.com/couplecal-calendar-service:latest",
      "portMappings": [
        {
          "containerPort": 4001,
          "protocol": "tcp"
        }
      ],
      "environment": [
        {"name": "NODE_ENV", "value": "production"},
        {"name": "PORT", "value": "4001"},
        {"name": "DATABASE_URL", "valueFrom": "arn:aws:secretsmanager:..."}
      ],
      "logConfiguration": {
        "logDriver": "awslogs",
        "options": {
          "awslogs-group": "/ecs/couplecal-calendar-service",
          "awslogs-region": "us-east-1",
          "awslogs-stream-prefix": "ecs"
        }
      },
      "healthCheck": {
        "command": ["CMD-SHELL", "curl -f http://localhost:4001/health || exit 1"],
        "interval": 30,
        "timeout": 5,
        "retries": 3,
        "startPeriod": 60
      }
    }
  ]
}
```

**Auto-Scaling Configuration**:
```yaml
scaling_policy:
  target_tracking:
    - metric: CPUUtilization
      target_value: 70
    - metric: MemoryUtilization
      target_value: 80
    - metric: RequestCountPerTarget
      target_value: 1000

  min_capacity: 2
  max_capacity: 20
  scale_in_cooldown: 300  # 5 minutes
  scale_out_cooldown: 60  # 1 minute
```

---

### 3. Database Layer

#### PostgreSQL (AWS RDS)

**Configuration**:
```yaml
# RDS Instance Specifications
instance_class: db.r6g.xlarge  # 4 vCPU, 32 GB RAM
engine: postgres
engine_version: 15.4
storage_type: gp3
allocated_storage: 100  # GB
max_allocated_storage: 1000  # Auto-scaling
multi_az: true
backup_retention_period: 7  # days
preferred_backup_window: "03:00-04:00"
preferred_maintenance_window: "sun:04:00-sun:05:00"

# Read Replica Configuration
read_replica_count: 2
replica_instance_class: db.r6g.large
replica_regions:
  - us-east-1a
  - us-east-1b

# Performance Insights
performance_insights_enabled: true
performance_insights_retention_period: 7  # days

# Enhanced Monitoring
monitoring_interval: 60  # seconds
monitoring_role_arn: "arn:aws:iam::..."
```

**Connection Pooling** (PgBouncer):
```ini
[databases]
couplecal = host=rds-primary.xxx.rds.amazonaws.com port=5432 dbname=couplecal

[pgbouncer]
pool_mode = transaction
max_client_conn = 1000
default_pool_size = 25
reserve_pool_size = 5
reserve_pool_timeout = 3
```

#### Redis (AWS ElastiCache)

**Configuration**:
```yaml
# Cluster Configuration
cluster_mode_enabled: true
node_type: cache.r6g.large  # 2 vCPU, 13.07 GB RAM
num_node_groups: 3  # Shards
replicas_per_node_group: 2
engine_version: 7.0
automatic_failover_enabled: true
multi_az_enabled: true

# Snapshot Configuration
snapshot_retention_limit: 5  # days
snapshot_window: "03:00-05:00"

# Parameter Group
parameters:
  maxmemory-policy: allkeys-lru
  timeout: 300
  tcp-keepalive: 300
```

---

### 4. AI/LLM Orchestration Layer

**Architecture**: AWS Lambda + Step Functions

**Lambda Function Configuration**:
```yaml
# lambda-ai-orchestrator/config.yml
function_name: couplecal-ai-orchestrator
runtime: python3.11
memory: 3008  # MB (for local LLM fallback)
timeout: 900  # 15 minutes max
ephemeral_storage: 10240  # 10 GB
layers:
  - pytorch-layer
  - transformers-layer
  - custom-dependencies-layer

environment:
  OPENAI_API_KEY: "{{resolve:secretsmanager:openai-key}}"
  ANTHROPIC_API_KEY: "{{resolve:secretsmanager:anthropic-key}}"
  GOOGLE_AI_API_KEY: "{{resolve:secretsmanager:google-ai-key}}"
  FALLBACK_STRATEGY: "primary->fallback1->fallback2->local"
  CACHE_ENABLED: "true"
  REDIS_ENDPOINT: "redis-cluster.xxx.cache.amazonaws.com"

vpc_config:
  subnet_ids:
    - subnet-xxx
    - subnet-yyy
  security_group_ids:
    - sg-zzz
```

**Step Functions Workflow** (LLM Fallback):
```json
{
  "Comment": "AI Agent Orchestration with Fallback",
  "StartAt": "TryPrimaryLLM",
  "States": {
    "TryPrimaryLLM": {
      "Type": "Task",
      "Resource": "arn:aws:lambda:us-east-1:xxx:function:llm-primary",
      "TimeoutSeconds": 30,
      "Catch": [
        {
          "ErrorEquals": ["States.ALL"],
          "Next": "TryFallback1"
        }
      ],
      "Next": "Success"
    },
    "TryFallback1": {
      "Type": "Task",
      "Resource": "arn:aws:lambda:us-east-1:xxx:function:llm-fallback1",
      "TimeoutSeconds": 30,
      "Catch": [
        {
          "ErrorEquals": ["States.ALL"],
          "Next": "TryFallback2"
        }
      ],
      "Next": "Success"
    },
    "TryFallback2": {
      "Type": "Task",
      "Resource": "arn:aws:lambda:us-east-1:xxx:function:llm-fallback2",
      "TimeoutSeconds": 30,
      "Catch": [
        {
          "ErrorEquals": ["States.ALL"],
          "Next": "TryLocalLLM"
        }
      ],
      "Next": "Success"
    },
    "TryLocalLLM": {
      "Type": "Task",
      "Resource": "arn:aws:lambda:us-east-1:xxx:function:llm-local",
      "TimeoutSeconds": 60,
      "Catch": [
        {
          "ErrorEquals": ["States.ALL"],
          "Next": "Failure"
        }
      ],
      "Next": "Success"
    },
    "Success": {
      "Type": "Succeed"
    },
    "Failure": {
      "Type": "Fail",
      "Error": "AllLLMsFailed",
      "Cause": "All LLM providers failed"
    }
  }
}
```

---

### 5. Background Workers

**Technology**: Node.js on AWS ECS Fargate

**Worker Types**:

1. **Reminder Scheduler Worker**
   - Polls Redis reminder queue
   - Triggers notifications at scheduled times
   - Concurrency: 5 concurrent reminders

2. **Image Processing Worker**
   - Processes uploaded calendar images
   - OCR + Vision LLM pipeline
   - Concurrency: 3 concurrent images

3. **Calendar Sync Worker**
   - Syncs with external calendars (Google, Outlook)
   - Runs every 15 minutes
   - Concurrency: 10 concurrent users

4. **Task Carry-Forward Worker**
   - Daily reconciliation of uncompleted tasks
   - Runs at 11:59 PM
   - Batch processing

**SQS Queue Configuration**:
```yaml
# Reminder Queue
reminder_queue:
  visibility_timeout: 300  # 5 minutes
  message_retention_period: 345600  # 4 days
  receive_message_wait_time: 20  # Long polling
  dead_letter_queue:
    max_receive_count: 3
    target_arn: "arn:aws:sqs:us-east-1:xxx:reminder-dlq"

# Image Processing Queue
image_queue:
  visibility_timeout: 600  # 10 minutes
  message_retention_period: 86400  # 1 day
  receive_message_wait_time: 20
  dead_letter_queue:
    max_receive_count: 2
    target_arn: "arn:aws:sqs:us-east-1:xxx:image-dlq"
```

---

## CI/CD Pipeline

### Pipeline Architecture

```mermaid
graph LR
    DEV[Developer] -->|git push| GITHUB[GitHub]
    GITHUB -->|webhook| GHA[GitHub Actions]
    GHA -->|build| TEST[Run Tests]
    TEST -->|pass| BUILD[Build Docker Images]
    BUILD -->|push| ECR[AWS ECR]
    ECR -->|trigger| DEPLOY_STAGING[Deploy to Staging]
    DEPLOY_STAGING -->|manual approval| DEPLOY_PROD[Deploy to Production]
    DEPLOY_PROD -->|notify| SLACK[Slack Notification]

    GHA -->|security scan| SNYK[Snyk Security]
    GHA -->|code quality| SONAR[SonarCloud]
```

### GitHub Actions Workflow

```yaml
# .github/workflows/deploy.yml
name: Build and Deploy CoupleCal

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]

env:
  AWS_REGION: us-east-1
  ECR_REGISTRY: 123456789.dkr.ecr.us-east-1.amazonaws.com

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Setup Node.js
        uses: actions/setup-node@v3
        with:
          node-version: '18'
          cache: 'npm'

      - name: Install dependencies
        run: npm ci

      - name: Run linter
        run: npm run lint

      - name: Run unit tests
        run: npm run test:unit

      - name: Run integration tests
        run: npm run test:integration
        env:
          DATABASE_URL: ${{ secrets.TEST_DATABASE_URL }}

      - name: Generate coverage report
        run: npm run test:coverage

      - name: Upload coverage to Codecov
        uses: codecov/codecov-action@v3

  security-scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Run Snyk security scan
        uses: snyk/actions/node@master
        env:
          SNYK_TOKEN: ${{ secrets.SNYK_TOKEN }}

      - name: Run Trivy vulnerability scanner
        uses: aquasecurity/trivy-action@master
        with:
          scan-type: 'fs'
          scan-ref: '.'

  build-and-push:
    needs: [test, security-scan]
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main' || github.ref == 'refs/heads/develop'

    strategy:
      matrix:
        service: [calendar, task, notification, voice, image, user, api-gateway, web]

    steps:
      - uses: actions/checkout@v3

      - name: Configure AWS credentials
        uses: aws-actions/configure-aws-credentials@v2
        with:
          aws-access-key-id: ${{ secrets.AWS_ACCESS_KEY_ID }}
          aws-secret-access-key: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
          aws-region: ${{ env.AWS_REGION }}

      - name: Login to Amazon ECR
        id: login-ecr
        uses: aws-actions/amazon-ecr-login@v1

      - name: Build, tag, and push image
        env:
          ECR_REGISTRY: ${{ steps.login-ecr.outputs.registry }}
          IMAGE_TAG: ${{ github.sha }}
        run: |
          docker build -t $ECR_REGISTRY/couplecal-${{ matrix.service }}:$IMAGE_TAG \
            -f services/${{ matrix.service }}/Dockerfile .
          docker push $ECR_REGISTRY/couplecal-${{ matrix.service }}:$IMAGE_TAG
          docker tag $ECR_REGISTRY/couplecal-${{ matrix.service }}:$IMAGE_TAG \
            $ECR_REGISTRY/couplecal-${{ matrix.service }}:latest
          docker push $ECR_REGISTRY/couplecal-${{ matrix.service }}:latest

  deploy-staging:
    needs: build-and-push
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/develop'
    environment: staging

    steps:
      - name: Configure AWS credentials
        uses: aws-actions/configure-aws-credentials@v2
        with:
          aws-access-key-id: ${{ secrets.AWS_ACCESS_KEY_ID }}
          aws-secret-access-key: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
          aws-region: ${{ env.AWS_REGION }}

      - name: Deploy to ECS (Staging)
        run: |
          aws ecs update-service \
            --cluster couplecal-staging \
            --service calendar-service \
            --force-new-deployment

      - name: Wait for deployment
        run: |
          aws ecs wait services-stable \
            --cluster couplecal-staging \
            --services calendar-service

      - name: Run smoke tests
        run: |
          curl -f https://staging-api.couplecal.com/health || exit 1

  deploy-production:
    needs: deploy-staging
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    environment: production

    steps:
      - name: Configure AWS credentials
        uses: aws-actions/configure-aws-credentials@v2
        with:
          aws-access-key-id: ${{ secrets.AWS_ACCESS_KEY_ID }}
          aws-secret-access-key: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
          aws-region: ${{ env.AWS_REGION }}

      - name: Blue/Green Deployment to ECS
        run: |
          # Deploy to "green" environment
          aws ecs update-service \
            --cluster couplecal-production \
            --service calendar-service-green \
            --force-new-deployment

          # Wait for green to be stable
          aws ecs wait services-stable \
            --cluster couplecal-production \
            --services calendar-service-green

          # Smoke tests on green
          curl -f https://green-api.couplecal.com/health || exit 1

          # Switch traffic to green (update ALB target group)
          aws elbv2 modify-listener \
            --listener-arn ${{ secrets.PROD_LISTENER_ARN }} \
            --default-actions Type=forward,TargetGroupArn=${{ secrets.GREEN_TG_ARN }}

          # Wait 5 minutes for traffic to settle
          sleep 300

          # Shut down blue environment
          aws ecs update-service \
            --cluster couplecal-production \
            --service calendar-service-blue \
            --desired-count 0

      - name: Notify Slack
        uses: slackapi/slack-github-action@v1
        with:
          webhook-url: ${{ secrets.SLACK_WEBHOOK }}
          payload: |
            {
              "text": "Production deployment completed for commit ${{ github.sha }}"
            }
```

---

## Monitoring and Observability

### CloudWatch Dashboards

**Dashboard Configuration**:
```yaml
# cloudwatch-dashboard.yml
dashboard_name: CoupleCal-Production

widgets:
  - type: metric
    title: API Request Rate
    metrics:
      - namespace: AWS/ApplicationELB
        metric: RequestCount
        stat: Sum
        period: 60

  - type: metric
    title: API Latency (p50, p95, p99)
    metrics:
      - namespace: AWS/ApplicationELB
        metric: TargetResponseTime
        stat: p50
      - namespace: AWS/ApplicationELB
        metric: TargetResponseTime
        stat: p95
      - namespace: AWS/ApplicationELB
        metric: TargetResponseTime
        stat: p99

  - type: metric
    title: Database Connections
    metrics:
      - namespace: AWS/RDS
        metric: DatabaseConnections
        dimensions:
          DBInstanceIdentifier: couplecal-primary

  - type: metric
    title: Redis CPU Utilization
    metrics:
      - namespace: AWS/ElastiCache
        metric: CPUUtilization
        dimensions:
          CacheClusterId: couplecal-redis

  - type: metric
    title: LLM API Call Success Rate
    metrics:
      - namespace: CoupleCal/AI
        metric: LLMAPICallSuccess
        stat: Average

  - type: log
    title: Error Logs (Last 1 Hour)
    log_group: /ecs/couplecal
    query: |
      fields @timestamp, @message
      | filter level = "ERROR"
      | sort @timestamp desc
      | limit 20
```

### CloudWatch Alarms

```yaml
# alarms.yml
alarms:
  - name: High-API-Latency
    metric: TargetResponseTime
    threshold: 1000  # ms
    evaluation_periods: 2
    period: 60
    statistic: Average
    comparison: GreaterThanThreshold
    alarm_actions:
      - arn:aws:sns:us-east-1:xxx:couplecal-alerts

  - name: High-Error-Rate
    metric: HTTPCode_Target_5XX_Count
    threshold: 50
    evaluation_periods: 2
    period: 60
    statistic: Sum
    comparison: GreaterThanThreshold
    alarm_actions:
      - arn:aws:sns:us-east-1:xxx:couplecal-alerts

  - name: Database-CPU-High
    metric: CPUUtilization
    namespace: AWS/RDS
    threshold: 80
    evaluation_periods: 3
    period: 300
    statistic: Average
    comparison: GreaterThanThreshold
    alarm_actions:
      - arn:aws:sns:us-east-1:xxx:couplecal-alerts

  - name: LLM-Fallback-Rate-High
    metric: LLMFallbackRate
    namespace: CoupleCal/AI
    threshold: 0.2  # 20% fallback rate
    evaluation_periods: 2
    period: 300
    statistic: Average
    comparison: GreaterThanThreshold
    alarm_actions:
      - arn:aws:sns:us-east-1:xxx:couplecal-alerts
```

### Distributed Tracing (AWS X-Ray)

**X-Ray Configuration**:
```javascript
// backend/middleware/xray.js
const AWSXRay = require('aws-xray-sdk-core');
const AWS = AWSXRay.captureAWS(require('aws-sdk'));

// Instrument HTTP requests
const http = AWSXRay.captureHTTPs(require('http'));
const https = AWSXRay.captureHTTPs(require('https'));

// Custom subsegments for LLM calls
async function callLLM(prompt) {
  const segment = AWSXRay.getSegment();
  const subsegment = segment.addNewSubsegment('LLM-API-Call');

  subsegment.addAnnotation('provider', 'openai');
  subsegment.addMetadata('prompt_length', prompt.length);

  try {
    const response = await openai.chat.completions.create({...});
    subsegment.addMetadata('response_tokens', response.usage.total_tokens);
    subsegment.close();
    return response;
  } catch (error) {
    subsegment.addError(error);
    subsegment.close();
    throw error;
  }
}
```

---

## Cost Estimation

### Monthly Infrastructure Costs (Production)

| Service | Configuration | Monthly Cost |
|---------|--------------|--------------|
| **Compute** |
| ECS Fargate (API) | 4 vCPU, 8GB RAM, 2-20 tasks | $300-$1,500 |
| ECS Fargate (Workers) | 2 vCPU, 4GB RAM, 2-5 tasks | $150-$375 |
| Lambda (AI Orchestrator) | 3GB, 100K invocations/day | $250 |
| **Database** |
| RDS PostgreSQL (Primary) | db.r6g.xlarge, 100GB | $450 |
| RDS Read Replicas (2) | db.r6g.large each | $450 |
| ElastiCache Redis | cache.r6g.large, 3 shards | $600 |
| **Storage** |
| S3 (Images) | 500GB, 1M requests | $15 |
| EBS (Backups) | 200GB | $20 |
| **Networking** |
| Application Load Balancer | 2 ALBs | $40 |
| Data Transfer | 1TB outbound | $90 |
| **AI/LLM** |
| OpenAI API | ~3M tokens/day | $300 |
| Pinecone | 1M vectors | $70 |
| **Monitoring** |
| CloudWatch | Logs, metrics, dashboards | $50 |
| **CDN** |
| CloudFlare | Pro plan | $20 |
| **Total** | | **$2,805 - $4,230/month** |

### Cost Optimization Strategies

1. **Reserved Instances**: Save 30-50% on RDS and ElastiCache
2. **Spot Instances**: Use for non-critical workers (50-90% savings)
3. **S3 Lifecycle**: Move old images to Glacier after 6 months
4. **LLM Caching**: Reduce API calls by 50% (saves $150/month)
5. **Auto-scaling**: Scale down during low-traffic hours

**Optimized Monthly Cost**: ~$2,000/month

---

## Disaster Recovery Plan

### Backup Strategy

```yaml
# Automated Backups
database:
  automated_snapshots: true
  retention_period: 7  # days
  backup_window: "03:00-04:00"
  point_in_time_recovery: true

redis:
  automated_snapshots: true
  retention_period: 5  # days
  snapshot_window: "03:00-05:00"

s3:
  versioning: enabled
  lifecycle_rules:
    - transition_to_glacier: 180  # days
    - expire_after: 730  # 2 years

database_logical_backup:
  frequency: daily
  tool: pg_dump
  storage: s3://couplecal-backups/
  encryption: AES-256
  retention: 30  # days
```

### Recovery Procedures

**RTO/RPO Targets**:
- **Recovery Time Objective (RTO)**: 4 hours
- **Recovery Point Objective (RPO)**: 1 hour

**Disaster Scenarios**:

1. **Database Failure**:
   - Automatic failover to standby (RDS Multi-AZ): < 2 minutes
   - Manual restore from snapshot: 30-60 minutes
   - Point-in-time recovery: 1-2 hours

2. **Region Outage**:
   - Failover to secondary region: 2-4 hours
   - Requires manual DNS update and database restore

3. **Data Corruption**:
   - Restore from last known good snapshot
   - Replay transaction logs to minimize data loss

**Disaster Recovery Runbook**: See `docs/operations/DR_RUNBOOK.md`

---

## Security Hardening

### Network Security

```yaml
# VPC Configuration
vpc:
  cidr: 10.0.0.0/16
  subnets:
    public:
      - 10.0.1.0/24  # AZ-1
      - 10.0.2.0/24  # AZ-2
    private:
      - 10.0.10.0/24  # AZ-1 (API services)
      - 10.0.11.0/24  # AZ-2 (API services)
    database:
      - 10.0.20.0/24  # AZ-1 (RDS, Redis)
      - 10.0.21.0/24  # AZ-2 (RDS, Redis)

# Security Groups
security_groups:
  alb:
    ingress:
      - port: 443
        source: 0.0.0.0/0
        protocol: tcp

  api:
    ingress:
      - port: 4000-4006
        source: sg-alb
        protocol: tcp
    egress:
      - port: 5432
        destination: sg-database
      - port: 6379
        destination: sg-redis
      - port: 443
        destination: 0.0.0.0/0  # For external APIs

  database:
    ingress:
      - port: 5432
        source: sg-api
        protocol: tcp

  redis:
    ingress:
      - port: 6379
        source: sg-api
        protocol: tcp
```

### Secrets Management

```yaml
# AWS Secrets Manager
secrets:
  - name: couplecal/database/credentials
    rotation_enabled: true
    rotation_days: 30

  - name: couplecal/openai/api-key
    rotation_enabled: false

  - name: couplecal/jwt/secret
    rotation_enabled: true
    rotation_days: 90

# Environment variables (ECS Task Definition)
environment_secrets:
  - name: DATABASE_URL
    valueFrom: arn:aws:secretsmanager:us-east-1:xxx:secret:couplecal/database/credentials

  - name: OPENAI_API_KEY
    valueFrom: arn:aws:secretsmanager:us-east-1:xxx:secret:couplecal/openai/api-key
```

---

## Conclusion

This deployment architecture provides:

1. **High Availability**: Multi-AZ deployment with automatic failover
2. **Scalability**: Auto-scaling for compute and database
3. **Security**: Network isolation, encryption, secrets management
4. **Cost Optimization**: Right-sized resources with auto-scaling
5. **Disaster Recovery**: Automated backups with clear RTO/RPO
6. **Observability**: Comprehensive monitoring and tracing

The infrastructure is production-ready and can support thousands of families with sub-second latency and 99.9% uptime.
