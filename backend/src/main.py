from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import API routers
from src.api.auth import router as auth_router
from src.api.todos import router as todos_router

# Initialize logging
from src.utils.logging import get_logger
logger = get_logger(__name__)

# Initialize database tables
from src.database.init_db import create_tables
try:
    create_tables()
except Exception as e:
    logger.error(f"Failed to create database tables: {e}")
    print(f"Database initialization error: {e}")

app = FastAPI(title="Todo API", version="1.0.0")

app = FastAPI(title="Todo API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers
app.include_router(auth_router, prefix="/api/auth", tags=["auth"])
app.include_router(todos_router, prefix="/api/todos", tags=["todos"])

@app.get("/")
def read_root():
    return {"message": "Todo API is running!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}