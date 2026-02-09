@echo off
REM Setup script for Todo-Full-Stack-App backend (Windows)

echo Setting up Todo-Full-Stack-App backend...

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Upgrade pip
python -m pip install --upgrade pip

REM Install dependencies
echo Installing backend dependencies...
pip install -r backend/requirements.txt

REM Run database migrations
echo Running database migrations...
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head

echo Setup complete! To run the application:
echo 1. Activate your virtual environment: venv\Scripts\activate
echo 2. Start the backend: cd backend && uvicorn main:app --reload