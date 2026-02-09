# Data Model: Todo Web App — Authentication & Security

## Overview

This document defines the data entities and relationships for the authentication and security feature of the Todo Web App.

## Entities

### User Entity

**Fields:**
- `id` (string/UUID): Unique identifier for the user
- `email` (string): Unique email address for login (required, validated)
- `name` (string): Display name for the user (optional)
- `createdAt` (timestamp): Account creation timestamp
- `updatedAt` (timestamp): Last account update timestamp
- `profile` (object): Additional user profile information (optional)

**Relationships:**
- One-to-many: User → Tasks (user owns multiple tasks)
- One-to-many: User → Sessions (user has multiple active sessions)

**Validation Rules:**
- Email must be unique and valid format
- Name must be 1-50 characters if provided
- Email and password are required for registration

### JWT Token Entity

**Fields:**
- `token` (string): JWT token string
- `userId` (string/UUID): Associated user ID
- `expiresAt` (timestamp): Token expiration time (7 days from creation)
- `createdAt` (timestamp): Token creation time
- `type` (string): Token type (e.g., "access")

**State Transitions:**
- Active → Expired (after 7 days)
- Active → Invalidated (on logout/revocation)

### Task Entity

**Fields:**
- `id` (int/UUID): Unique identifier for the task
- `title` (string): Task title (required)
- `description` (string): Task description (optional)
- `completed` (boolean): Completion status
- `userId` (string/UUID): Owner user ID (foreign key)
- `createdAt` (timestamp): Task creation timestamp
- `updatedAt` (timestamp): Last task update timestamp

**Relationships:**
- Many-to-one: Task → User (task belongs to one user)
- One-to-many: User → Task (user owns multiple tasks)

**Validation Rules:**
- Title must be 1-100 characters
- userId must reference an existing user
- Completed defaults to false

## API Contract

### Authentication Endpoints

**POST /api/auth/signup**
- Request: `{email: string, name: string, password: string}`
- Response: `{user: User, token: JWT Token}`

**POST /api/auth/signin**
- Request: `{email: string, password: string}`
- Response: `{user: User, token: JWT Token}`

**POST /api/auth/signout**
- Request: `Authorization: Bearer <token>`
- Response: `{success: boolean}`

### Protected Task Endpoints

**GET /api/v1/tasks**
- Request: `Authorization: Bearer <token>`
- Response: `{tasks: Task[]}` (filtered by authenticated user)

**POST /api/v1/tasks**
- Request: `Authorization: Bearer <token>`, `{title: string, description?: string}`
- Response: `{task: Task}` (user ID set from authenticated user)

**GET /api/v1/tasks/{taskId}**
- Request: `Authorization: Bearer <token>`
- Response: `{task: Task}` (only if owned by authenticated user)

**PUT /api/v1/tasks/{taskId}**
- Request: `Authorization: Bearer <token>`, `{title?: string, description?: string, completed?: boolean}`
- Response: `{task: Task}` (only if owned by authenticated user)

**DELETE /api/v1/tasks/{taskId}**
- Request: `Authorization: Bearer <token>`
- Response: `{message: string}` (only if owned by authenticated user)

## Security Constraints

### Data Isolation
- Each user can only access tasks where `userId` matches their authenticated ID
- Database queries must filter by authenticated user ID
- Unauthorized access attempts return 403 Forbidden

### Token Validation
- All protected endpoints require valid JWT in Authorization header
- Expired or invalid tokens return 401 Unauthorized
- Token expiration enforced at 7 days as specified