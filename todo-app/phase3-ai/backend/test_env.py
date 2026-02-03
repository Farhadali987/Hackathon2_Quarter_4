"""
Simple test to check if environment variables are loaded correctly
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '.'))

from src.config import settings

print("Current working directory:", os.getcwd())
print("Database URL from settings:", settings.database_url)
print("Is it SQLite?", settings.database_url.startswith("sqlite"))
print("Is it PostgreSQL?", settings.database_url.startswith("postgresql"))

# Also check the raw environment variable
import dotenv
dotenv.load_dotenv()
raw_db_url = os.getenv("DATABASE_URL")
print("Raw DATABASE_URL from environment:", raw_db_url)