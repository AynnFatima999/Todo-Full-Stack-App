import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.main import app
from src.database.init_db import create_tables

# Create database tables on startup
try:
    create_tables()
    print("Database tables created successfully!")
except Exception as e:
    print(f"Error creating database tables: {e}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)