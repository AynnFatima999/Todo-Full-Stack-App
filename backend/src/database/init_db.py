from sqlmodel import SQLModel
from core.config import settings
from sqlmodel import create_engine
from ..models.user import User
from ..models.todo import Todo

# Create engine with the same settings as in session.py
engine = create_engine(
    settings.DATABASE_URL,
    echo=True,
    pool_size=5,
    max_overflow=10,
    pool_pre_ping=True,
    pool_recycle=300,
)

def create_tables():
    """
    Create all database tables based on the SQLModel models.
    This function should be called when starting the application.
    """
    SQLModel.metadata.create_all(engine)
    print("Database tables created successfully!")

if __name__ == "__main__":
    create_tables()