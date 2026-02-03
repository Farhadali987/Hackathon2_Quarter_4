"""
Debug script to check environment loading
"""
import os
from dotenv import load_dotenv

# Load environment
load_dotenv()

print("Environment variables:")
print("- DATABASE_URL from os.environ:", os.environ.get('DATABASE_URL'))
print("- Current working directory:", os.getcwd())
print("- Files in current directory:", os.listdir('.'))

# Now try to import settings
try:
    from src.config import settings
    print("\nSettings values:")
    print("- Database URL from settings:", settings.database_url)
    print("- Type of database URL:", type(settings.database_url))
except Exception as e:
    print(f"\nError importing settings: {e}")
    import traceback
    traceback.print_exc()