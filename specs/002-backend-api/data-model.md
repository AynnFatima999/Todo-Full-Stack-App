# Data Model: Todo Web App Backend & API

## Core Entities

### Todo Entity
```mermaid
classDiagram
    class Todo {
        <<entity>>
        +int id
        +string title
        +string? description
        +bool completed
        +int user_id
        +datetime created_at
        +datetime updated_at
    }
```

#### Attributes
- `id`: Primary key, auto-incrementing integer
- `title`: Required string, maximum 255 characters, represents the todo title
- `description`: Optional string, maximum 1000 characters, detailed description of the todo
- `completed`: Boolean flag indicating completion status (default: false)
- `user_id`: Foreign key reference to user, ensures data isolation
- `created_at`: Timestamp of record creation (auto-generated)
- `updated_at`: Timestamp of last update (auto-generated)

#### Constraints
- All todos must have a valid user_id for data isolation
- Title field is required and non-empty
- User_id determines ownership and access control

## Database Schema

### Tables

#### `todos` table
| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | SERIAL | PRIMARY KEY | Unique identifier for each todo |
| title | VARCHAR(255) | NOT NULL | Title of the todo item |
| description | VARCHAR(1000) | NULLABLE | Optional description of the todo |
| completed | BOOLEAN | NOT NULL, DEFAULT FALSE | Completion status |
| user_id | INTEGER | NOT NULL, FOREIGN KEY | References user who owns this todo |
| created_at | TIMESTAMP | NOT NULL, DEFAULT NOW() | Creation timestamp |
| updated_at | TIMESTAMP | NOT NULL, DEFAULT NOW() | Last update timestamp |

#### Indexes
- `idx_todos_user_id`: Index on user_id for efficient user-based filtering
- `idx_todos_completed`: Index on completed field for efficient status queries
- `idx_todos_created_at`: Index on creation timestamp for ordering

## API Data Contracts

### Request Bodies

#### Create Todo
```json
{
  "title": "string (required, max 255 chars)",
  "description": "string (optional, max 1000 chars)",
  "completed": "boolean (optional, default false)"
}
```

#### Update Todo
```json
{
  "title": "string (optional, max 255 chars)",
  "description": "string (optional, max 1000 chars)",
  "completed": "boolean (optional)"
}
```

#### Toggle Completion
```json
{
  "completed": "boolean (required)"
}
```

### Response Objects

#### Todo Resource
```json
{
  "id": "integer",
  "title": "string",
  "description": "string or null",
  "completed": "boolean",
  "user_id": "integer",
  "created_at": "ISO 8601 datetime string",
  "updated_at": "ISO 8601 datetime string"
}
```

#### Success Response Wrapper
```json
{
  "success": "boolean",
  "data": "object",
  "message": "string"
}
```

#### Error Response Wrapper
```json
{
  "success": "boolean",
  "error": {
    "code": "string",
    "message": "string"
  }
}
```

## Relationships
- Todos belong to Users (one-to-many relationship through user_id foreign key)
- Each user can have multiple todos
- Data access is restricted by user_id

## Security Considerations
- All queries must filter by user_id to ensure data isolation
- Direct access to todos without proper user_id validation is prohibited
- Foreign key constraints prevent orphaned records
- All API endpoints must validate user identity from JWT token
- User_id in database record must match user_id from JWT claims

## API Filtering
- GET /tasks can accept query parameters for filtering
- `completed` parameter to filter by completion status
- `limit` and `offset` for pagination
- All filtering occurs within the user's own data only