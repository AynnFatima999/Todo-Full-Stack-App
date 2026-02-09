# Quickstart: Todo Web App Backend & API

## Overview
This specification defines a secure, user-isolated REST API for todo management using JWT authentication. The API enforces strict data isolation between users while providing full CRUD functionality with proper authentication on all endpoints.

## Prerequisites
- Python 3.9+
- FastAPI framework
- SQLModel for database modeling
- Neon PostgreSQL database
- JWT authentication middleware

## Setup Instructions

### 1. Environment Configuration
```bash
# Copy environment template
cp .env.example .env

# Update with your Neon PostgreSQL connection string
DATABASE_URL="postgresql://username:password@host:port/database"
SECRET_KEY="your-secret-key-here"
```

### 2. Dependencies Installation
```bash
pip install fastapi uvicorn sqlmodel psycopg2-binary python-jose[cryptography] passlib[bcrypt] python-multipart
```

### 3. Database Initialization
```bash
# Initialize database tables
python -c "from backend.db.init_db import init_db; init_db()"
```

## API Endpoints

### Todo Management (JWT required for all)
- `GET /api/v1/tasks` - Retrieve authenticated user's tasks with optional filtering
- `POST /api/v1/tasks` - Create new task for authenticated user
- `GET /api/v1/tasks/{id}` - Get specific task owned by user
- `PUT /api/v1/tasks/{id}` - Update specific task owned by user
- `DELETE /api/v1/tasks/{id}` - Delete specific task owned by user
- `PATCH /api/v1/tasks/{id}/completion` - Toggle completion status of task

## Authentication Flow

1. User authenticates to obtain JWT token
2. Client includes `Authorization: Bearer <jwt_token>` header on all API requests
3. Backend validates JWT token and extracts user identity from claims
4. Requests are processed with user-specific data isolation based on JWT user_id

## Example Requests

### Creating a Task
```http
POST /api/v1/tasks
Authorization: Bearer <valid_jwt_token>
Content-Type: application/json

{
  "title": "Complete project",
  "description": "Finish the todo app implementation"
}
```

### Retrieving User's Tasks
```http
GET /api/v1/tasks
Authorization: Bearer <valid_jwt_token>
```

### Updating a Task
```http
PUT /api/v1/tasks/123
Authorization: Bearer <valid_jwt_token>
Content-Type: application/json

{
  "title": "Updated task title",
  "completed": true
}
```

### Toggling Task Completion
```http
PATCH /api/v1/tasks/123/completion
Authorization: Bearer <valid_jwt_token>
Content-Type: application/json

{
  "completed": true
}
```

## Response Format
```json
{
  "success": true,
  "data": {},
  "message": "Operation completed successfully"
}
```

## Error Handling
- `400 Bad Request` - Invalid request parameters or body
- `401 Unauthorized` - Missing or invalid JWT token
- `403 Forbidden` - User attempting to access data they don't own
- `404 Not Found` - Requested resource doesn't exist
- `500 Internal Server Error` - Unexpected server error

## Security Measures
- JWT token validation on every endpoint requiring authentication
- User ID extraction from JWT token for data isolation
- Input validation and sanitization using Pydantic schemas
- Parameterized queries to prevent SQL injection
- Rate limiting to prevent API abuse