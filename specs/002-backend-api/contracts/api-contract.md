# API Contract: Todo Web App Backend & API

## Overview

This document defines the API contract for the Todo Web App backend, specifying all endpoints, request/response schemas, authentication requirements, and error handling patterns.

## Base URL
```
https://api.todo-web-app.com/api/v1
```

## Authentication

All endpoints require JWT authentication using the Bearer scheme:
```
Authorization: Bearer <jwt_token>
```

## Common Response Structure

### Success Response
```json
{
  "success": true,
  "data": {},
  "message": "Operation completed successfully"
}
```

### Error Response
```json
{
  "success": false,
  "error": {
    "code": "ERROR_CODE",
    "message": "Human-readable error message"
  }
}
```

## Endpoints

### 1. Get User's Tasks
- **Method**: `GET`
- **Path**: `/tasks`
- **Authentication**: Required (JWT)
- **Description**: Retrieve all tasks for the authenticated user

#### Request
Headers:
```
Authorization: Bearer <valid_jwt_token>
```

Query Parameters:
- `limit` (optional): Number of tasks to return (default: 100, max: 1000)
- `offset` (optional): Number of tasks to skip (default: 0)
- `completed` (optional): Filter by completion status (true/false)

#### Response (200)
```json
{
  "success": true,
  "data": {
    "tasks": [
      {
        "id": 1,
        "title": "string",
        "description": "string or null",
        "completed": "boolean",
        "user_id": "integer",
        "created_at": "ISO 8601 datetime string",
        "updated_at": "ISO 8601 datetime string"
      }
    ],
    "total_count": "integer"
  },
  "message": "Tasks retrieved successfully"
}
```

#### Error Responses
- `401 Unauthorized`: Invalid or missing JWT token
- `500 Internal Server Error`: Server error occurred

---

### 2. Create Task
- **Method**: `POST`
- **Path**: `/tasks`
- **Authentication**: Required (JWT)
- **Description**: Create a new task for the authenticated user

#### Request
Headers:
```
Authorization: Bearer <valid_jwt_token>
Content-Type: application/json
```

Body:
```json
{
  "title": "string (required, max 255 chars)",
  "description": "string (optional, max 1000 chars)",
  "completed": "boolean (optional, default false)"
}
```

#### Response (201)
```json
{
  "success": true,
  "data": {
    "id": 1,
    "title": "string",
    "description": "string or null",
    "completed": "boolean",
    "user_id": "integer",
    "created_at": "ISO 8601 datetime string",
    "updated_at": "ISO 8601 datetime string"
  },
  "message": "Task created successfully"
}
```

#### Error Responses
- `400 Bad Request`: Invalid request body
- `401 Unauthorized`: Invalid or missing JWT token
- `500 Internal Server Error`: Server error occurred

---

### 3. Get Specific Task
- **Method**: `GET`
- **Path**: `/tasks/{id}`
- **Authentication**: Required (JWT)
- **Description**: Retrieve a specific task by ID for the authenticated user

#### Path Parameters
- `id` (required): Task ID

#### Request
Headers:
```
Authorization: Bearer <valid_jwt_token>
```

#### Response (200)
```json
{
  "success": true,
  "data": {
    "id": 1,
    "title": "string",
    "description": "string or null",
    "completed": "boolean",
    "user_id": "integer",
    "created_at": "ISO 8601 datetime string",
    "updated_at": "ISO 8601 datetime string"
  },
  "message": "Task retrieved successfully"
}
```

#### Error Responses
- `401 Unauthorized`: Invalid or missing JWT token
- `403 Forbidden`: User doesn't have access to this task
- `404 Not Found`: Task not found
- `500 Internal Server Error`: Server error occurred

---

### 4. Update Task
- **Method**: `PUT`
- **Path**: `/tasks/{id}`
- **Authentication**: Required (JWT)
- **Description**: Update a specific task by ID for the authenticated user

#### Path Parameters
- `id` (required): Task ID

#### Request
Headers:
```
Authorization: Bearer <valid_jwt_token>
Content-Type: application/json
```

Body:
```json
{
  "title": "string (optional, max 255 chars)",
  "description": "string (optional, max 1000 chars)",
  "completed": "boolean (optional)"
}
```

#### Response (200)
```json
{
  "success": true,
  "data": {
    "id": 1,
    "title": "string",
    "description": "string or null",
    "completed": "boolean",
    "user_id": "integer",
    "created_at": "ISO 8601 datetime string",
    "updated_at": "ISO 8601 datetime string"
  },
  "message": "Task updated successfully"
}
```

#### Error Responses
- `400 Bad Request`: Invalid request body
- `401 Unauthorized`: Invalid or missing JWT token
- `403 Forbidden`: User doesn't have access to this task
- `404 Not Found`: Task not found
- `500 Internal Server Error`: Server error occurred

---

### 5. Delete Task
- **Method**: `DELETE`
- **Path**: `/tasks/{id}`
- **Authentication**: Required (JWT)
- **Description**: Delete a specific task by ID for the authenticated user

#### Path Parameters
- `id` (required): Task ID

#### Request
Headers:
```
Authorization: Bearer <valid_jwt_token>
```

#### Response (200)
```json
{
  "success": true,
  "data": null,
  "message": "Task deleted successfully"
}
```

#### Error Responses
- `401 Unauthorized`: Invalid or missing JWT token
- `403 Forbidden`: User doesn't have access to this task
- `404 Not Found`: Task not found
- `500 Internal Server Error`: Server error occurred

---

### 6. Toggle Task Completion
- **Method**: `PATCH`
- **Path**: `/tasks/{id}/completion`
- **Authentication**: Required (JWT)
- **Description**: Toggle the completion status of a specific task

#### Path Parameters
- `id` (required): Task ID

#### Request
Headers:
```
Authorization: Bearer <valid_jwt_token>
Content-Type: application/json
```

Body:
```json
{
  "completed": "boolean (required)"
}
```

#### Response (200)
```json
{
  "success": true,
  "data": {
    "id": 1,
    "title": "string",
    "description": "string or null",
    "completed": "boolean",
    "user_id": "integer",
    "created_at": "ISO 8601 datetime string",
    "updated_at": "ISO 8601 datetime string"
  },
  "message": "Task completion status updated successfully"
}
```

#### Error Responses
- `400 Bad Request`: Invalid request body
- `401 Unauthorized`: Invalid or missing JWT token
- `403 Forbidden`: User doesn't have access to this task
- `404 Not Found`: Task not found
- `500 Internal Server Error`: Server error occurred

## Error Codes

| Code | HTTP Status | Description |
|------|-------------|-------------|
| AUTH_001 | 401 | Missing authentication token |
| AUTH_002 | 401 | Invalid authentication token |
| AUTH_003 | 401 | Expired authentication token |
| AUTH_004 | 403 | Insufficient permissions |
| VALIDATION_001 | 400 | Invalid request parameters |
| VALIDATION_002 | 400 | Required field missing |
| VALIDATION_003 | 400 | Field value out of range |
| RESOURCE_001 | 404 | Resource not found |
| SERVER_001 | 500 | Internal server error |
| SERVER_002 | 500 | Database connection error |

## Rate Limits

- Default: 100 requests per minute per authenticated user
- Burst: Up to 10 additional requests allowed in a short window

## Data Types

- `string`: UTF-8 encoded text
- `integer`: 32-bit signed integer
- `boolean`: true or false
- `datetime`: ISO 8601 formatted date-time string