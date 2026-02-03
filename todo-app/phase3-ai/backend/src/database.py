"""
Database connection and session management for Phase III Todo AI Chatbot.
Implements connection pooling and async session handling.
"""

from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy.pool import NullPool
from typing import AsyncGenerator, Generator
import re

from config import settings


# Handle different database types
print(f"Original database URL: {settings.database_url}")
# Force SQLite for testing
database_url = "sqlite+aiosqlite:///./todo_app.db"
print(f"Forced to SQLite URL: {database_url}")

# Create async engine with connection pooling
if database_url.startswith("sqlite+aiosqlite"):
    # SQLite doesn't support connection pooling, so use NullPool
    engine = create_async_engine(
        database_url,
        poolclass=NullPool,
        echo=settings.app_env == "development",
    )

    # Create async session factory for SQLite
    AsyncSessionLocal = async_sessionmaker(
        engine,
        class_=AsyncSession,
        expire_on_commit=False,
        autocommit=False,
        autoflush=False,
    )
else:
    # Create async engine with connection pooling for other databases
    engine = create_async_engine(
        database_url,
        pool_size=settings.database_pool_size,
        max_overflow=settings.database_max_overflow,
        pool_pre_ping=True,
        echo=settings.app_env == "development",
    )

    # Create async session factory
    AsyncSessionLocal = async_sessionmaker(
        engine,
        class_=AsyncSession,
        expire_on_commit=False,
        autocommit=False,
        autoflush=False,
    )


# Create sync engine and session factory for compatibility
sync_engine = create_engine(database_url.replace("+asyncpg", "").replace("+aiosqlite", ""))
SyncSessionLocal = sessionmaker(bind=sync_engine, expire_on_commit=False)

# Base class for SQLAlchemy models
Base = declarative_base()


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """Dependency for FastAPI routes to get database session."""
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()


def get_session() -> Generator:
    """Dependency for sync database operations."""
    session = SyncSessionLocal()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


async def init_db():
    """Initialize database tables (for development only)."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def close_db():
    """Close database connections."""
    await engine.dispose()
