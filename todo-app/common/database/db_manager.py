"""Database connection utilities for the todo application."""

import asyncio
import logging
from typing import AsyncGenerator, Optional

from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.pool import AsyncAdaptedQueuePool

from todo_app.common.config.app_config import config


class DatabaseManager:
    """Manages database connections and sessions for the application."""
    
    def __init__(self):
        self.engine = None
        self.sessionmaker = None
        self.logger = logging.getLogger(__name__)
    
    def initialize(self):
        """Initialize the database manager with connection settings."""
        try:
            # Create the async engine
            self.engine = create_async_engine(
                config.database_url,
                poolclass=AsyncAdaptedQueuePool,
                pool_size=config.database_pool_size,
                max_overflow=config.database_pool_overflow,
                echo=config.debug,  # Log SQL statements in debug mode
                future=True,
            )
            
            # Create the async sessionmaker
            self.sessionmaker = async_sessionmaker(
                bind=self.engine,
                class_=AsyncSession,
                expire_on_commit=False,
                autoflush=True,
                autocommit=False,
            )
            
            self.logger.info(f"Database manager initialized with URL: {config.database_url}")
        except Exception as e:
            self.logger.error(f"Failed to initialize database manager: {e}")
            raise
    
    async def close(self):
        """Close the database connection."""
        if self.engine:
            await self.engine.dispose()
            self.logger.info("Database connection closed")
    
    def get_session(self) -> AsyncGenerator[AsyncSession, None]:
        """Get an async database session."""
        if not self.sessionmaker:
            raise RuntimeError("Database manager not initialized")
        
        async def get() -> AsyncGenerator[AsyncSession, None]:
            async with self.sessionmaker() as session:
                try:
                    yield session
                except Exception:
                    await session.rollback()
                    raise
                finally:
                    await session.close()
        
        return get()
    
    async def ping(self) -> bool:
        """Test the database connection."""
        if not self.engine:
            return False
        
        try:
            async with self.engine.connect() as conn:
                await conn.execute("SELECT 1")
            return True
        except Exception as e:
            self.logger.error(f"Database ping failed: {e}")
            return False
    
    async def create_tables(self):
        """Create all database tables."""
        if not self.engine:
            raise RuntimeError("Database manager not initialized")
        
        # Import models here to avoid circular imports
        from todo_app.common.models.sql_models import Base
        
        async with self.engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
        
        self.logger.info("Database tables created successfully")
    
    async def drop_tables(self):
        """Drop all database tables."""
        if not self.engine:
            raise RuntimeError("Database manager not initialized")
        
        # Import models here to avoid circular imports
        from todo_app.common.models.sql_models import Base
        
        async with self.engine.begin() as conn:
            await conn.run_sync(Base.metadata.drop_all)
        
        self.logger.info("Database tables dropped successfully")


# Global database manager instance
db_manager = DatabaseManager()


async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    """Dependency to get database session."""
    async for session in db_manager.get_session():
        yield session


async def init_db():
    """Initialize the database connection and create tables."""
    db_manager.initialize()
    await db_manager.create_tables()


async def close_db():
    """Close the database connection."""
    await db_manager.close()


def get_connection_info():
    """Get database connection information."""
    return {
        "database_url": config.database_url,
        "pool_size": config.database_pool_size,
        "pool_overflow": config.database_pool_overflow,
        "debug_mode": config.debug
    }