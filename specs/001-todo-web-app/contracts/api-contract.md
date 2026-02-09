# API Contract: Todo Full-Stack Web Application

## Authentication Endpoints

### Register User
- **Endpoint**: `POST /api/auth/register`
- **Request**:
  ```json
  {
    "email": "user@example.com",
    "password": "securePassword123",
    "name": "John Doe"
  }
  ```
- **Response (201)**:
  ```json
  {
    "id": "uuid-string",
    "email": "user@example.com",
    "name": "John Doe",
    "created_at": "2026-02-05T10:30:00Z"
  }
  ```
- **Response (400)**: Invalid input
- **Response (409)**: Email already exists

### Login User
- **Endpoint**: `POST /api/auth/login`
- **Request**:
  ```json
  {
    "email": "user@example.com",
    "password": "securePassword123"
  }
  ```
- **Response (200)**:
  ```json
  {
    "access_token": "jwt-token-string",
    "token_type": "bearer",
    "user": {
      "id": "uuid-string",
      "email": "user@example.com",
      "name": "John Doe"
    }
  }
  ```
- **Response (401)**: Invalid credentials

## Todo Management Endpoints

### Get User's Todos
- **Endpoint**: `GET /api/todos`
- **Headers**: `Authorization: Bearer {jwt-token}`
- **Response (200)**:
  ```json
  {
    "todos": [
      {
        "id": "uuid-string",
        "title": "Sample Todo",
        "description": "Todo description",
        "is_completed": false,
        "user_id": "user-uuid",
        "created_at": "2026-02-05T10:30:00Z",
        "updated_at": "2026-02-05T10:30:00Z",
        "due_date": "2026-02-10T00:00:00Z"
      }
    ]
  }
  ```
- **Response (401)**: Unauthorized

### Create Todo
- **Endpoint**: `POST /api/todos`
- **Headers**: `Authorization: Bearer {jwt-token}`
- **Request**:
  ```json
  {
    "title": "New Todo Item",
    "description": "Detailed description of the task",
    "due_date": "2026-02-10T00:00:00Z"
  }
  ```
- **Response (201)**:
  ```json
  {
    "id": "uuid-string",
    "title": "New Todo Item",
    "description": "Detailed description of the task",
    "is_completed": false,
    "user_id": "user-uuid",
    "created_at": "2026-02-05T10:30:00Z",
    "updated_at": "2026-02-05T10:30:00Z",
    "due_date": "2026-02-10T00:00:00Z"
  }
  ```
- **Response (400)**: Invalid input
- **Response (401)**: Unauthorized

### Update Todo
- **Endpoint**: `PUT /api/todos/{id}`
- **Headers**: `Authorization: Bearer {jwt-token}`
- **Request**:
  ```json
  {
    "title": "Updated Todo Title",
    "description": "Updated description",
    "is_completed": true,
    "due_date": "2026-02-10T00:00:00Z"
  }
  ```
- **Response (200)**:
  ```json
  {
    "id": "uuid-string",
    "title": "Updated Todo Title",
    "description": "Updated description",
    "is_completed": true,
    "user_id": "user-uuid",
    "created_at": "2026-02-05T10:30:00Z",
    "updated_at": "2026-02-05T11:00:00Z",
    "due_date": "2026-02-10T00:00:00Z"
  }
  ```
- **Response (401)**: Unauthorized
- **Response (404)**: Todo not found
- **Response (403)**: Todo does not belong to user

### Delete Todo
- **Endpoint**: `DELETE /api/todos/{id}`
- **Headers**: `Authorization: Bearer {jwt-token}`
- **Response (204)**: Success, no content
- **Response (401)**: Unauthorized
- **Response (404)**: Todo not found
- **Response (403)**: Todo does not belong to user

### Toggle Todo Completion
- **Endpoint**: `PATCH /api/todos/{id}/toggle`
- **Headers**: `Authorization: Bearer {jwt-token}`
- **Response (200)**:
  ```json
  {
    "id": "uuid-string",
    "title": "Todo Title",
    "description": "Todo description",
    "is_completed": true,
    "user_id": "user-uuid",
    "created_at": "2026-02-05T10:30:00Z",
    "updated_at": "2026-02-05T11:15:00Z",
    "due_date": "2026-02-10T00:00:00Z"
  }
  ```
- **Response (401)**: Unauthorized
- **Response (404)**: Todo not found
- **Response (403)**: Todo does not belong to user

## Error Response Format

All error responses follow this format:
```json
{
  "detail": "Human-readable error message"
}
```