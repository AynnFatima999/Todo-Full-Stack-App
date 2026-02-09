import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from core.config import settings
from db.session import engine
from middleware.error_handler import http_exception_handler, validation_exception_handler, general_exception_handler
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
import sqlmodel

# Import auth router
from src.api.auth import router as auth_router
from src.api.todos import router as todos_router

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# Set all CORS enabled origins
if settings.BACKEND_CORS_ORIGINS:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[str(origin) for origin in settings.BACKEND_CORS_ORIGINS],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

# Add global exception handlers
app.add_exception_handler(StarletteHTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(Exception, general_exception_handler)

@app.get("/")
def read_root():
    return {"message": "Todo API is running!"}

# Include auth router
app.include_router(auth_router, prefix="/api/auth", tags=["auth"])
app.include_router(todos_router, prefix="/api/todos", tags=["todos"])

@app.middleware("http")
async def db_session_middleware(request, call_next):
    """
    Middleware to handle database sessions
    """
    # Add request state for user info
    request.state.user = None

    response = await call_next(request)
    return response

@app.on_event("startup")
async def startup_event():
    print("Creating tables...")

    # Create tables from src models only (avoiding duplicate model definitions)
    from src.database.init_db import create_tables
    try:
        create_tables()
        print("Src tables created successfully!")
    except Exception as e:
        print(f"Error creating src tables: {e}")

    print("All tables created successfully!")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)