# API Documentation Template

## [API Name] API

### Overview

[Mô tả ngắn gọn về API này làm gì]

**Base URL**: `https://api.example.com/v1`
**Version**: v1.0.0

### Authentication

```
Authorization: Bearer <token>
```

[Mô tả phương thức authentication]

---

## Endpoints

### [Method] /path/to/endpoint

**Description**: [Mô tả endpoint này làm gì]

**Authentication**: Required / Optional

#### Request

**Headers**:

| Header | Type | Required | Description |
|--------|------|----------|-------------|
| Authorization | string | Yes | Bearer token |
| Content-Type | string | Yes | application/json |

**Path Parameters**:

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| id | string | Yes | Resource ID |

**Query Parameters**:

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| page | int | 1 | Page number |
| limit | int | 20 | Items per page |

**Request Body**:

```json
{
  "field1": "string",
  "field2": 123,
  "nested": {
    "key": "value"
  }
}
```

#### Response

**Success (200 OK)**:

```json
{
  "success": true,
  "data": {
    "id": "abc123",
    "field1": "value"
  },
  "message": "Success"
}
```

**Error Responses**:

| Status | Code | Description |
|--------|------|-------------|
| 400 | BAD_REQUEST | Invalid request body |
| 401 | UNAUTHORIZED | Missing or invalid token |
| 403 | FORBIDDEN | Insufficient permissions |
| 404 | NOT_FOUND | Resource not found |
| 500 | INTERNAL_ERROR | Server error |

```json
{
  "success": false,
  "error": {
    "code": "ERROR_CODE",
    "message": "Error description"
  }
}
```

#### Example

**Request**:

```bash
curl -X POST https://api.example.com/v1/resource \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"field1": "value"}'
```

**Response**:

```json
{
  "success": true,
  "data": {
    "id": "new-id",
    "field1": "value"
  }
}
```

---

## Data Models

### Model Name

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| id | string | Yes | Unique identifier |
| name | string | Yes | Display name |
| created_at | datetime | Yes | Creation timestamp |
| updated_at | datetime | No | Last update timestamp |

---

## Rate Limiting

- **Rate**: 100 requests/minute
- **Headers**: `X-RateLimit-Remaining`, `X-RateLimit-Reset`

---

## Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | YYYY-MM-DD | Initial release |
