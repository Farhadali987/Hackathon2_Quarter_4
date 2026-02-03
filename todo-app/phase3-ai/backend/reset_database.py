"""
Database reset script for Todo Application
This script drops all tables and recreates them with the correct schema
"""

from sqlmodel import SQLModel, text
from src.database import engine
from src.models import User, Todo, Project, TodoTagLink

def reset_database():
    """
    Drop all tables and recreate them
    WARNING: This will delete all data in the database!
    """
    print("⚠️  WARNING: This will delete all data in the database!")
    print("Dropping all tables...")

    # Use raw SQL to drop all tables with CASCADE to handle dependencies
    with engine.begin() as conn:
        # Drop all tables in the public schema with CASCADE
        conn.execute(text("""
            DO $$ DECLARE
                r RECORD;
            BEGIN
                FOR r IN (SELECT tablename FROM pg_tables WHERE schemaname = 'public') LOOP
                    EXECUTE 'DROP TABLE IF EXISTS ' || quote_ident(r.tablename) || ' CASCADE';
                END LOOP;
            END $$;
        """))

    print("✓ All tables dropped")

    # Create all tables with correct schema
    print("Creating tables with correct schema...")
    SQLModel.metadata.create_all(engine)
    print("✓ All tables created successfully")

    print("\n✅ Database reset complete!")
    print("You can now start the backend server.")

if __name__ == "__main__":
    reset_database()
