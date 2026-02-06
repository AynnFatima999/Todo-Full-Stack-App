import os
from typing import List, Optional
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Todo API"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"

    # Database settings - using the Neon PostgreSQL URL from environment
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql://username:password@localhost:5432/todo_app")

    # CORS settings
    BACKEND_CORS_ORIGINS: List[str] = []

    # JWT settings - using BETTER_AUTH_SECRET for compatibility with Better Auth
    SECRET_KEY: str = os.getenv("BETTER_AUTH_SECRET", os.getenv("SECRET_KEY", "your-secret-key-change-in-production"))
    ALGORITHM: str = "HS256"
    # Set token expiry to 7 days (7 * 24 * 60 = 10080 minutes) as required by spec
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "10080"))

    class Config:
        case_sensitive = True

settings = Settings()