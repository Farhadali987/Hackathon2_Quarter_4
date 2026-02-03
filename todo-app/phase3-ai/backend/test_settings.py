"""
Test script to isolate the settings loading issue
"""
import os
import sys

# Print current environment before loading anything
print("BEFORE imports:")
print("DATABASE_URL in os.environ:", os.environ.get('DATABASE_URL'))

# Add the current directory to the path
sys.path.insert(0, os.getcwd())

# Load the .env file manually first
from dotenv import load_dotenv
load_dotenv()

print("\nAFTER load_dotenv():")
print("DATABASE_URL in os.environ:", os.environ.get('DATABASE_URL'))

# Now try to import and create settings
try:
    from pydantic_settings import BaseSettings
    from typing import Optional
    
    class TestSettings(BaseSettings):
        database_url: str
        
        class Config:
            env_file = ".env"
            case_sensitive = False
    
    print("\nTrying to create TestSettings...")
    test_settings = TestSettings()
    print("TestSettings database_url:", test_settings.database_url)
    
except Exception as e:
    print(f"\nError with TestSettings: {e}")
    import traceback
    traceback.print_exc()

print("\nTrying the actual settings...")
try:
    from src.config import settings
    print("Actual settings database_url:", settings.database_url)
except Exception as e:
    print(f"Error with actual settings: {e}")
    import traceback
    traceback.print_exc()