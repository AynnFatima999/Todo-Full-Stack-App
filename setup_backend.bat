#!/bin/bash
# Setup script for Todo-Full-Stack-App backend

echo "Setting up Todo-Full-Stack-App backend..."

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python -m venv venv
fi

# Activate virtual environment
source venv/bin/activate  # On Windows use: venv\Scripts\activate

# Upgrade pip
pip install --upgrade pip

# Install dependencies
echo "Installing backend dependencies..."
pip install -r backend/requirements.txt

# Run database migrations
echo "Running database migrations..."
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head

echo "Setup complete! To run the application:"
echo "1. Activate your virtual environment: source venv/bin/activate"
echo "2. Start the backend: cd backend && uvicorn main:app --reload"