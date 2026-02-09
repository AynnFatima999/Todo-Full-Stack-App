# Quickstart Guide: Todo Full-Stack Web Application

## Prerequisites
- Node.js 18+ installed
- Python 3.11+ installed
- PostgreSQL-compatible database (Neon Serverless PostgreSQL recommended)
- Git installed

## Environment Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd <repository-name>
```

2. Install backend dependencies:
```bash
cd backend
pip install -r requirements.txt
```

3. Install frontend dependencies:
```bash
cd ../frontend
npm install
```

## Configuration

1. Create environment files in both backend and frontend directories:

**Backend (.env)**:
```env
DATABASE_URL="postgresql://username:password@localhost:5432/todo_app"
BETTER_AUTH_SECRET="your-super-secret-jwt-key-here-make-it-long-and-random"
```

**Frontend (.env.local)**:
```env
NEXT_PUBLIC_API_BASE_URL="http://localhost:8000"
NEXTAUTH_URL="http://localhost:3000"
```

2. Set up your Neon PostgreSQL database and update the DATABASE_URL accordingly

## Running the Application

### Backend (FastAPI server)
```bash
cd backend
uvicorn src.main:app --reload --port 8000
```

### Frontend (Next.js development server)
```bash
cd frontend
npm run dev
```

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register a new user
- `POST /api/auth/login` - Login and get JWT token
- `POST /api/auth/logout` - Logout (optional)

### Todo Management
- `GET /api/todos` - Get user's todos
- `POST /api/todos` - Create a new todo
- `PUT /api/todos/{id}` - Update a todo
- `DELETE /api/todos/{id}` - Delete a todo
- `PATCH /api/todos/{id}/toggle` - Toggle completion status

## Development Commands

### Backend
```bash
# Run tests
pytest

# Format code
black src/

# Lint code
flake8 src/
```

### Frontend
```bash
# Run tests
npm test

# Build for production
npm run build

# Lint code
npm run lint
```

## Troubleshooting

1. **Database Connection Issues**: Ensure your PostgreSQL server is running and credentials are correct in .env
2. **Authentication Issues**: Verify that BETTER_AUTH_SECRET is the same in both backend and frontend environments
3. **CORS Errors**: Check that frontend URL is properly configured in backend CORS settings