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

    # Parse CORS origins from environment variable if available, otherwise use defaults
    @classmethod
    def parse_cors_origins(cls) -> List[str]:
        cors_env = os.getenv("BACKEND_CORS_ORIGINS", "")
        if cors_env:
            return [origin.strip() for origin in cors_env.split(",") if origin.strip()]
        return [
            "http://localhost:3000",
            "http://localhost:3001",
            "http://127.0.0.1:3000",
            "http://127.0.0.1:3001",
            "http://localhost:8000",
            "http://127.0.0.1:8000",
            "http://localhost:3002",  # Added for when port 3000/3001 is in use
            "http://127.0.0.1:3002",
            "https://frontend-aynprojects.vercel.app",  # Deployed frontend URL
            "https://aynn12-todo-web.hf.space",  # Deployed backend URL (self-access)
        ]

    BACKEND_CORS_ORIGINS: List[str] = []

    def __init__(self, **values):
        super().__init__(**values)
        # Set BACKEND_CORS_ORIGINS from the parsed list
        object.__setattr__(self, 'BACKEND_CORS_ORIGINS', self.parse_cors_origins())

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
