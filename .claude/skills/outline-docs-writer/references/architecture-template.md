# Architecture Documentation Template

## [System Name] Architecture

### Overview

[Mô tả tổng quan về hệ thống và mục đích]

**Version**: 1.0
**Last Updated**: YYYY-MM-DD
**Author**: [Name]

---

## System Context

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        Clients                               │
│  ┌─────────┐  ┌─────────┐  ┌─────────┐                     │
│  │   Web   │  │ Mobile  │  │  Admin  │                     │
│  └────┬────┘  └────┬────┘  └────┬────┘                     │
└───────┼────────────┼────────────┼───────────────────────────┘
        │            │            │
        ▼            ▼            ▼
┌─────────────────────────────────────────────────────────────┐
│                     API Gateway                              │
│                    (Load Balancer)                           │
└─────────────────────────┬───────────────────────────────────┘
                          │
        ┌─────────────────┼─────────────────┐
        ▼                 ▼                 ▼
┌───────────────┐ ┌───────────────┐ ┌───────────────┐
│   Service A   │ │   Service B   │ │   Service C   │
│   (Auth)      │ │   (Core)      │ │   (Worker)    │
└───────┬───────┘ └───────┬───────┘ └───────┬───────┘
        │                 │                 │
        ▼                 ▼                 ▼
┌─────────────────────────────────────────────────────────────┐
│                      Data Layer                              │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐                  │
│  │ PostgreSQL│  │  Redis   │  │  S3/MinIO│                  │
│  └──────────┘  └──────────┘  └──────────┘                  │
└─────────────────────────────────────────────────────────────┘
```

### Components

| Component | Responsibility | Technology |
|-----------|---------------|------------|
| API Gateway | Routing, rate limiting, auth | Nginx/Kong |
| Auth Service | Authentication, authorization | Go/JWT |
| Core Service | Business logic | Go/Fiber |
| Database | Data persistence | PostgreSQL |
| Cache | Session, caching | Redis |

---

## Component Details

### [Component Name]

**Purpose**: [Mô tả mục đích]

**Responsibilities**:
- [Responsibility 1]
- [Responsibility 2]

**Dependencies**:
- [Dependency 1] - [Purpose]
- [Dependency 2] - [Purpose]

**API/Interface**:
- Exposes: [REST API / gRPC / Event]
- Consumes: [Services it calls]

**Data Store**:
- Database: [Name, type]
- Cache: [If applicable]

---

## Data Architecture

### Database Schema

```sql
-- Core tables
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    username VARCHAR(255) UNIQUE NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE resources (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id),
    name VARCHAR(255) NOT NULL,
    data JSONB,
    created_at TIMESTAMP DEFAULT NOW()
);
```

### Data Flow

```
User Request → Gateway → Auth Check → Service → Database
                                         ↓
                                      Cache
                                         ↓
                                     Response
```

---

## Security Architecture

### Authentication Flow

1. User submits credentials
2. Auth service validates against LDAP/DB
3. JWT token issued
4. Token included in subsequent requests
5. Gateway validates token on each request

### Security Measures

| Layer | Measure | Implementation |
|-------|---------|----------------|
| Transport | TLS 1.3 | Nginx |
| Auth | JWT + Refresh | Auth Service |
| Data | Encryption at rest | PostgreSQL |
| API | Rate limiting | Gateway |

---

## Deployment Architecture

### Infrastructure

```
┌─────────────────────────────────────────────┐
│             Production Environment           │
├─────────────────────────────────────────────┤
│  Load Balancer (HAProxy/Nginx)              │
│       │                                      │
│  ┌────┴────┐                                │
│  │ App x3  │  (Horizontal scaling)          │
│  └────┬────┘                                │
│       │                                      │
│  ┌────┴────┐                                │
│  │ DB (HA) │  (Primary + Replica)           │
│  └─────────┘                                │
└─────────────────────────────────────────────┘
```

### Scaling Strategy

- **Horizontal**: App servers behind load balancer
- **Vertical**: Database with read replicas
- **Caching**: Redis for session and frequently accessed data

---

## Design Decisions

### ADR-001: [Decision Title]

**Status**: Accepted
**Date**: YYYY-MM-DD

**Context**: [Bối cảnh dẫn đến quyết định]

**Decision**: [Quyết định được đưa ra]

**Consequences**:
- Positive: [Lợi ích]
- Negative: [Hạn chế]

---

## References

- [Link to related docs]
- [External references]
