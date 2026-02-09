# Todo-Full-Stack-App Backend

This is the backend component of the Todo-Full-Stack-App, built with FastAPI and SQLModel.

## Features

- RESTful API endpoints for todo management
- SQLModel for database modeling
- Alembic for database migrations
- PostgreSQL database support
- JWT-based authentication (to be implemented)

## Setup

1. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

2. Activate the virtual environment:
   - On Linux/Mac: `source venv/bin/activate`
   - On Windows: `venv\Scripts\activate`

3. Install dependencies:
   ```bash
   pip install -r backend/requirements.txt
   ```

4. Set up environment variables:
   Copy `.env.example` to `.env` and update the values as needed

5. Run database migrations:
   ```bash
   alembic revision --autogenerate -m "Initial migration"
   alembic upgrade head
   ```

6. Start the development server:
   ```bash
   cd backend
   uvicorn main:app --reload
   ```

The API will be available at `http://localhost:8000`.

## API Endpoints

- `GET /` - Root endpoint
- `GET /api/v1/tasks/` - Get all tasks
- `POST /api/v1/tasks/` - Create a new task
- `GET /api/v1/tasks/{task_id}` - Get a specific task
- `PUT /api/v1/tasks/{task_id}` - Update a specific task
- `DELETE /api/v1/tasks/{task_id}` - Delete a specific task

## Running Tests

To run the tests:

```bash
cd backend
pytest
```