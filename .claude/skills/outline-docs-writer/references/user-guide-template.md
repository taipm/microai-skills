# User Guide Template

## [Product/Feature Name] User Guide

### Introduction

[Giới thiệu ngắn về product/feature và mục đích của guide này]

**Version**: 1.0
**Last Updated**: YYYY-MM-DD

---

## Prerequisites

Trước khi bắt đầu, đảm bảo bạn có:

- [ ] [Requirement 1]
- [ ] [Requirement 2]
- [ ] [Requirement 3]

---

## Quick Start

### Step 1: Installation

```bash
# Clone repository
git clone https://github.com/org/repo.git
cd repo

# Install dependencies
go mod download
```

### Step 2: Configuration

Tạo file `.env` từ template:

```bash
cp .env.example .env
```

Cập nhật các biến sau:

```env
# Database
DATABASE_URL=postgres://user:pass@localhost:5432/dbname

# Server
PORT=8080
ENV=development

# Authentication
JWT_SECRET=your-secret-key
```

### Step 3: Run

```bash
# Development mode
go run main.go

# Production build
go build -o app && ./app
```

---

## Configuration Reference

### Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| PORT | No | 8080 | Server port |
| DATABASE_URL | Yes | - | PostgreSQL connection string |
| JWT_SECRET | Yes | - | Secret key for JWT signing |
| LOG_LEVEL | No | info | Logging level (debug/info/warn/error) |

### Configuration File

```yaml
# config.yaml
server:
  port: 8080
  timeout: 30s

database:
  host: localhost
  port: 5432
  name: appdb

logging:
  level: info
  format: json
```

---

## Features

### Feature 1: [Name]

**Description**: [Mô tả feature]

**How to use**:

1. [Step 1]
2. [Step 2]
3. [Step 3]

**Example**:

```bash
# Command example
curl -X POST http://localhost:8080/api/feature1 \
  -H "Content-Type: application/json" \
  -d '{"key": "value"}'
```

### Feature 2: [Name]

[Tương tự như trên]

---

## Common Tasks

### Task 1: [Name]

```bash
# Commands for task
```

### Task 2: [Name]

```bash
# Commands for task
```

---

## Troubleshooting

### Common Issues

#### Issue: Connection refused

**Symptoms**: Cannot connect to server

**Solution**:
1. Check if server is running: `ps aux | grep app`
2. Verify port is not in use: `lsof -i :8080`
3. Check firewall rules

#### Issue: Authentication failed

**Symptoms**: 401 Unauthorized response

**Solution**:
1. Verify JWT token is valid
2. Check token expiration
3. Ensure correct Authorization header format

### Error Messages

| Error Code | Message | Solution |
|------------|---------|----------|
| E001 | Database connection failed | Check DATABASE_URL |
| E002 | Invalid token | Re-authenticate |
| E003 | Rate limit exceeded | Wait and retry |

### Logs

Log files location: `/var/log/app/`

```bash
# View recent logs
tail -f /var/log/app/app.log

# Search for errors
grep ERROR /var/log/app/app.log
```

---

## FAQ

**Q: How do I reset my password?**
A: [Answer]

**Q: Can I use this with Docker?**
A: [Answer]

**Q: How do I upgrade to a new version?**
A: [Answer]

---

## Support

- **Documentation**: [Link]
- **Issues**: [GitHub Issues link]
- **Email**: support@example.com
