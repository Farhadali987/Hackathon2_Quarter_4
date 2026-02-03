"""
Script to check database connection and list all tables
"""

from src.database import engine
from sqlalchemy import text, inspect

def check_database():
    """
    Check database connection and list all tables
    """
    print("=" * 60)
    print("DATABASE CONNECTION CHECK")
    print("=" * 60)

    try:
        # Test connection
        with engine.connect() as conn:
            result = conn.execute(text("SELECT version()"))
            version = result.fetchone()[0]
            print(f"✅ Database connected successfully!")
            print(f"PostgreSQL version: {version[:50]}...")
            print()

            # Get current database name
            result = conn.execute(text("SELECT current_database()"))
            db_name = result.fetchone()[0]
            print(f"📊 Current database: {db_name}")
            print()

            # List all tables in public schema
            result = conn.execute(text("""
                SELECT table_name
                FROM information_schema.tables
                WHERE table_schema = 'public'
                ORDER BY table_name
            """))
            tables = result.fetchall()

            if tables:
                print(f"📋 Tables found in database ({len(tables)}):")
                for table in tables:
                    print(f"   - {table[0]}")

                    # Count rows in each table
                    count_result = conn.execute(text(f"SELECT COUNT(*) FROM {table[0]}"))
                    count = count_result.fetchone()[0]
                    print(f"     (contains {count} rows)")
            else:
                print("❌ No tables found in the database!")
                print()
                print("This means the tables were not created.")
                print("The reset_database.py script may not have worked correctly.")

            print()
            print("=" * 60)

    except Exception as e:
        print(f"❌ Error connecting to database: {e}")
        print()
        print("Check your DATABASE_URL in the .env file")

if __name__ == "__main__":
    check_database()
