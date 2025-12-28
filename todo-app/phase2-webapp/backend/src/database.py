"""
Database utilities and session management for the Todo Application
Configured for Neon PostgreSQL as specified in the project requirements
"""

from sqlmodel import create_engine, Session
from .models import User, Todo, TodoTagLink  # Import all models to register them
import os
from dotenv import load_dotenv
from typing import Generator

# Load environment variables
load_dotenv()

# Get database URL from environment variables
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost/dbname")

# Create the database engine
# For Neon, we'll use asyncpg driver which is more efficient for PostgreSQL
engine = create_engine(
    DATABASE_URL,
    echo=False,  # Set to True for SQL debugging
    pool_size=20,  # Connection pool size
    max_overflow=30,  # Maximum overflow connections
    pool_pre_ping=True,  # Verify connections before use
    pool_recycle=300,  # Recycle connections after 5 minutes
)


def create_db_and_tables():
    """
    Create database tables if they don't exist
    """
    User.metadata.create_all(engine)
    Todo.metadata.create_all(engine)
    TodoTagLink.metadata.create_all(engine)


def get_session() -> Generator[Session, None, None]:
    """
    Get a database session
    """
    with Session(engine) as session:
        yield session