import os
from typing import List
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "Todo API"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"

    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql://username:password@localhost:5432/todo_app"
    )

    BACKEND_CORS_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:3001",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:3001",
        "http://localhost:8000",
        "http://127.0.0.1:8000",
        "http://localhost:3002",  # Added for when port 3000/3001 is in use
        "http://127.0.0.1:3002",
    ]

    # 👇 THIS LINE FIXES THE CRASH
    BETTER_AUTH_SECRET: str | None = None

    SECRET_KEY: str = os.getenv(
        "BETTER_AUTH_SECRET",
        os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
    )

    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(
        os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "10080")
    )

    class Config:
        case_sensitive = True


settings = Settings()
