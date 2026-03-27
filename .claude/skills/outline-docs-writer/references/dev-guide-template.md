# Development Guide Template

## [Project Name] Development Guide

### Overview

Hướng dẫn này dành cho developers muốn contribute hoặc phát triển thêm cho dự án.

---

## Development Setup

### Requirements

- Go 1.21+
- PostgreSQL 15+
- Redis 7+
- Docker & Docker Compose (optional)

### Clone & Setup

```bash
# Clone repository
git clone https://github.com/org/repo.git
cd repo

# Install dependencies
go mod download

# Copy environment file
cp .env.example .env

# Start dependencies (PostgreSQL, Redis)
docker-compose up -d postgres redis

# Run migrations
go run cmd/migrate/main.go up

# Start development server
go run main.go
```

### IDE Setup

**VS Code Extensions**:
- Go (golang.go)
- GitLens
- REST Client

**GoLand**:
- Enable Go Modules integration
- Configure GOROOT and GOPATH

---

## Project Structure

```
.
├── cmd/                    # Application entrypoints
│   ├── server/            # Main server
│   └── migrate/           # Migration tool
├── internal/              # Private application code
│   ├── handlers/          # HTTP handlers
│   ├── services/          # Business logic
│   ├── repositories/      # Data access
│   └── models/            # Data models
├── pkg/                   # Public libraries
│   ├── auth/              # Authentication utilities
│   └── utils/             # Common utilities
├── api/                   # API definitions (OpenAPI/Swagger)
├── migrations/            # Database migrations
├── configs/               # Configuration files
├── scripts/               # Build and deploy scripts
├── tests/                 # Integration tests
├── docs/                  # Documentation
├── go.mod
├── go.sum
└── Makefile
```

---

## Coding Standards

### Go Style Guide

Tuân theo [Effective Go](https://go.dev/doc/effective_go) và [Go Code Review Comments](https://github.com/golang/go/wiki/CodeReviewComments).

**Naming**:
```go
// Good
func GetUserByID(id string) (*User, error)
var userCount int

// Bad
func get_user_by_id(Id string) (*User, error)
var user_count int
```

**Error Handling**:
```go
// Good - wrap errors with context
if err != nil {
    return fmt.Errorf("failed to get user %s: %w", id, err)
}

// Bad - naked returns
if err != nil {
    return err
}
```

**Project Conventions**:
- Use `internal/` for private packages
- Handlers only handle HTTP, delegate to services
- Services contain business logic
- Repositories handle data access

### Linting

```bash
# Run linter
golangci-lint run

# Auto-fix issues
golangci-lint run --fix
```

---

## Testing

### Running Tests

```bash
# All tests
go test ./...

# With coverage
go test -cover ./...

# Specific package
go test ./internal/services/...

# Verbose output
go test -v ./...
```

### Writing Tests

```go
func TestUserService_GetByID(t *testing.T) {
    // Arrange
    repo := mocks.NewUserRepository(t)
    service := services.NewUserService(repo)

    expectedUser := &models.User{ID: "123", Name: "Test"}
    repo.On("GetByID", "123").Return(expectedUser, nil)

    // Act
    user, err := service.GetByID("123")

    // Assert
    assert.NoError(t, err)
    assert.Equal(t, expectedUser, user)
    repo.AssertExpectations(t)
}
```

### Integration Tests

```bash
# Start test dependencies
docker-compose -f docker-compose.test.yml up -d

# Run integration tests
go test -tags=integration ./tests/...
```

---

## Database

### Migrations

```bash
# Create new migration
go run cmd/migrate/main.go create add_users_table

# Run migrations
go run cmd/migrate/main.go up

# Rollback last migration
go run cmd/migrate/main.go down

# Check status
go run cmd/migrate/main.go status
```

### Migration Example

```sql
-- migrations/001_create_users.up.sql
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    username VARCHAR(255) UNIQUE NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_users_email ON users(email);

-- migrations/001_create_users.down.sql
DROP TABLE IF EXISTS users;
```

---

## API Development

### Adding New Endpoint

1. Define handler in `internal/handlers/`
2. Add service method in `internal/services/`
3. Add repository method if needed
4. Register route in `internal/routes/`
5. Update API documentation
6. Write tests

### Example Handler

```go
// internal/handlers/user_handler.go
func (h *UserHandler) GetByID(c *fiber.Ctx) error {
    id := c.Params("id")

    user, err := h.service.GetByID(c.Context(), id)
    if err != nil {
        return c.Status(fiber.StatusNotFound).JSON(fiber.Map{
            "error": "User not found",
        })
    }

    return c.JSON(user)
}
```

---

## Git Workflow

### Branch Naming

- `feature/` - New features
- `fix/` - Bug fixes
- `hotfix/` - Urgent production fixes
- `refactor/` - Code refactoring
- `docs/` - Documentation updates

### Commit Messages

Follow [Conventional Commits](https://www.conventionalcommits.org/):

```
feat: add user authentication
fix: resolve database connection leak
docs: update API documentation
refactor: simplify error handling
test: add user service tests
```

### Pull Request Process

1. Create feature branch from `main`
2. Make changes and commit
3. Push and create PR
4. Request review
5. Address feedback
6. Merge after approval

---

## Debugging

### Local Debugging

```bash
# Run with delve
dlv debug ./cmd/server/main.go

# Attach to running process
dlv attach <pid>
```

### Logging

```go
import "log/slog"

slog.Info("Processing request",
    "user_id", userID,
    "action", "login",
)

slog.Error("Failed to process",
    "error", err,
    "user_id", userID,
)
```

---

## Deployment

### Build

```bash
# Development
go build -o bin/server ./cmd/server

# Production (optimized)
CGO_ENABLED=0 GOOS=linux go build -ldflags="-s -w" -o bin/server ./cmd/server
```

### Docker

```bash
# Build image
docker build -t app:latest .

# Run container
docker run -p 8080:8080 --env-file .env app:latest
```

---

## Useful Commands

```bash
# Format code
go fmt ./...

# Tidy dependencies
go mod tidy

# Generate mocks
go generate ./...

# Run all checks before commit
make check
```
