from sqlmodel import create_engine, Session
from sqlalchemy.pool import QueuePool
from core.config import settings

# Create engine with appropriate settings for PostgreSQL
engine = create_engine(
    settings.DATABASE_URL,
    echo=True,
    pool_size=5,
    max_overflow=10,
    pool_pre_ping=True,
    pool_recycle=300,
)

def get_session():
    with Session(engine) as session:
        yield session