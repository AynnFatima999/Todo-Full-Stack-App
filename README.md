# Todo Full-Stack Web Application

This is a modern multi-user todo application built with Next.js 16+ (App Router), FastAPI, SQLModel, Neon PostgreSQL, and Better Auth for JWT-based authentication.

## Features

- User registration and login with JWT authentication
- Create, read, update, and delete personal todo items
- Multi-user data isolation (users only see their own todos)
- Responsive web interface that works on all device sizes
- Secure authentication and authorization

## Tech Stack

- **Frontend**: Next.js 16+ with App Router
- **Backend**: Python FastAPI
- **ORM**: SQLModel
- **Database**: Neon Serverless PostgreSQL
- **Authentication**: Better Auth with JWT tokens
- **Styling**: Tailwind CSS

## Project Structure

```
backend/               # FastAPI backend
├── src/
│   ├── models/       # Database models
│   ├── api/          # API route definitions
│   ├── services/     # Business logic
│   ├── database/     # Database utilities
│   ├── utils/        # Utility functions
│   └── middleware/   # Middleware functions
├── requirements.txt
└── src/main.py

frontend/              # Next.js frontend
├── src/
│   ├── app/          # App Router pages and components
│   ├── types/        # TypeScript type definitions
│   └── lib/          # Utility functions
├── package.json
└── next.config.js
```

## Getting Started

### Prerequisites

- Node.js 18+
- Python 3.11+
- PostgreSQL (or Neon Serverless PostgreSQL account)
- Docker and Docker Compose (optional, for containerized deployment)

### Quick Setup with Script

1. Clone the repository
2. Set up environment variables in `.env` file
3. Run the setup script: `./setup_and_run.sh`

### Manual Installation

1. Clone the repository
2. Install backend dependencies: `cd backend && pip install -r requirements.txt`
3. Initialize the database: `cd backend && python init_db.py`
4. Install frontend dependencies: `cd frontend && npm install`
5. Set up environment variables in `.env` file
6. Run the backend: `cd backend && uvicorn src.main:app --reload`
7. Run the frontend: `cd frontend && npm run dev`

### Containerized Deployment

1. Set up environment variables in `.env` file
2. Run: `docker-compose up --build`

## Environment Variables

Create a `.env` file in the root directory with the following variables:

```
DATABASE_URL=postgresql://username:password@localhost:5432/todo_app
SECRET_KEY=your-secret-key-here-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
NEXT_PUBLIC_API_URL=http://localhost:8000
AUTH_SECRET=your-better-auth-secret-change-in-production
```

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register a new user
- `POST /api/auth/login` - Login a user
- `GET /api/auth/me` - Get current user info

### Todos
- `GET /api/todos` - Get user's todos (optional: ?completed=true/false)
- `POST /api/todos` - Create a new todo
- `GET /api/todos/{id}` - Get a specific todo
- `PUT /api/todos/{id}` - Update a todo
- `PATCH /api/todos/{id}/toggle` - Toggle completion status
- `DELETE /api/todos/{id}` - Delete a todo