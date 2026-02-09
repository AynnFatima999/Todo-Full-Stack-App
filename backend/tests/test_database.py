import pytest
from sqlmodel import SQLModel
from backend.db.session import engine
from backend.models.task import Task

def test_database_connection():
    """Test that we can connect to the database and create tables."""
    try:
        # This will attempt to create all tables defined in SQLModel metadata
        SQLModel.metadata.create_all(engine)
        print("Database connection successful and tables created!")
        assert True  # If we get here, the connection worked
    except Exception as e:
        print(f"Database connection failed: {e}")
        assert False

def test_task_model():
    """Test that the Task model is correctly defined."""
    # Check that the Task model has the expected fields
    assert hasattr(Task, '__table__')
    assert 'id' in Task.__table__.columns.keys()
    assert 'title' in Task.__table__.columns.keys()
    assert 'completed' in Task.__table__.columns.keys()
    print("Task model is correctly defined!")