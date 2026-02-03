"""
Clean test to check environment variables
"""
import os

# Check if the environment variable exists before any imports
print("Before any imports:")
print("DATABASE_URL in os.environ:", repr(os.environ.get('DATABASE_URL')))

# Check what files are in the current directory
print("Files in current directory:", os.listdir('.'))

# Check if .env file exists and read its content directly
if os.path.exists('.env'):
    print("\nContent of .env file:")
    with open('.env', 'r') as f:
        print(repr(f.read()))
else:
    print("\n.env file does not exist!")

# Now try to load the .env file
from dotenv import load_dotenv
print("\nLoading .env file...")
load_dotenv()

print("\nAfter loading .env:")
print("DATABASE_URL in os.environ:", repr(os.environ.get('DATABASE_URL')))