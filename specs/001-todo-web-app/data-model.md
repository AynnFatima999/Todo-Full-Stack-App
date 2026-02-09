# Data Model: Todo Full-Stack Web Application

## Entity: User
**Description**: Represents a registered user account with authentication credentials and personal information

**Fields**:
- id (UUID/string): Unique identifier for the user
- email (string): User's email address, used for login
- password_hash (string): Hashed password for authentication
- name (string): User's display name
- created_at (datetime): Timestamp when account was created
- updated_at (datetime): Timestamp when account was last updated
- is_active (boolean): Whether the account is active

**Validation Rules**:
- Email must be a valid email format
- Email must be unique across all users
- Password must meet security requirements (length, complexity)
- Name must not exceed 100 characters

**Relationships**:
- One-to-many with Todo entity (one user can have many todos)

## Entity: Todo
**Description**: Represents a user's personal task with properties like title, description, completion status, and ownership reference to User

**Fields**:
- id (UUID/string): Unique identifier for the todo item
- title (string): Title of the todo item
- description (string, optional): Detailed description of the task
- is_completed (boolean): Whether the task has been completed
- user_id (UUID/string): Foreign key linking to the owning user
- created_at (datetime): Timestamp when todo was created
- updated_at (datetime): Timestamp when todo was last updated
- due_date (datetime, optional): Optional deadline for the task

**Validation Rules**:
- Title must not be empty
- Title must not exceed 200 characters
- Description must not exceed 1000 characters
- user_id must reference an existing User
- Only the owning user can modify this todo

**State Transitions**:
- Created (is_completed = false) → Updated → Completed (is_completed = true)
- Created (is_completed = false) → Updated → Deleted

## Entity: JWT Token
**Description**: Represents an authenticated user session with time-limited validity

**Fields**:
- token (string): The JWT token string
- user_id (UUID/string): Reference to the authenticated user
- expires_at (datetime): Expiration timestamp for the token
- created_at (datetime): Timestamp when token was issued

**Validation Rules**:
- Token must follow JWT standard format
- Expires_at must be in the future
- User_id must reference an existing User

**Relationships**:
- Many-to-one with User entity (many tokens can be associated with one user over time)

## Database Relationships

```
User (1) <---> (Many) Todo
User.id ←→ Todo.user_id (foreign key)
```

## Indexes
- User.email (unique index for login performance)
- Todo.user_id (index for filtering user-specific todos)
- Todo.is_completed (index for filtering completed/incomplete tasks)
- JWT Token.expires_at (index for token expiration checks)