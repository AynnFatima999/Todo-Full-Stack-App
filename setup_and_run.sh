#!/bin/bash

echo "Setting up Todo Full-Stack Application..."

# Navigate to backend directory
cd backend

echo "Installing backend dependencies..."
pip install -r requirements.txt

echo "Initializing database..."
python init_db.py

if [ $? -eq 0 ]; then
    echo "✓ Database initialized successfully!"
else
    echo "✗ Database initialization failed!"
    exit 1
fi

echo "Starting backend server..."
uvicorn src.main:app --reload --port 8000 &

BACKEND_PID=$!

# Wait a moment for backend to start
sleep 3

# Navigate to frontend directory
cd ../frontend

echo "Installing frontend dependencies..."
npm install

if [ $? -eq 0 ]; then
    echo "✓ Frontend dependencies installed!"
else
    echo "✗ Frontend installation failed!"
    kill $BACKEND_PID
    exit 1
fi

echo "Starting frontend server..."
npm run dev

# Cleanup: kill backend when frontend stops
trap "kill $BACKEND_PID" EXIT