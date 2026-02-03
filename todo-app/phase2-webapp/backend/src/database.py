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
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo_app_test.db")

# Create the database engine
# Configure based on database type
if DATABASE_URL.startswith("sqlite"):
    engine = create_engine(
        DATABASE_URL,
        echo=False,  # Set to True for SQL debugging
        connect_args={"check_same_thread": False}  # Needed for SQLite
    )
else:
    # PostgreSQL configuration
    engine = create_engine(
        DATABASE_URL,
        echo=False,
        pool_size=20,
        max_overflow=30,
        pool_pre_ping=True,
        pool_recycle=300,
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