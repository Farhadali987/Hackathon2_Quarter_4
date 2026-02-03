#!/usr/bin/env python
"""
Script to run the Todo Application backend server
"""

import sys
import os
from pathlib import Path

print(f"Current working directory: {os.getcwd()}")
print(f"Python executable: {sys.executable}")
print(f"Python version: {sys.version}")

# Add the src directory to the Python path
src_path = Path(__file__).parent / "src"
print(f"Adding to Python path: {str(src_path)}")
sys.path.insert(0, str(src_path))

# Change to the backend directory to ensure proper imports
os.chdir(Path(__file__).parent)
print(f"Changed working directory to: {os.getcwd()}")

try:
    import uvicorn
    print("Successfully imported uvicorn")
except ImportError as e:
    print(f"Failed to import uvicorn: {e}")
    sys.exit(1)

try:
    # Import the app to check for errors
    from src.main import app
    print("Successfully imported app from src.main")
except ImportError as e:
    print(f"Failed to import app from src.main: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

if __name__ == "__main__":
    print("Starting FastAPI application...")
    # Run the FastAPI application
    uvicorn.run(
        "src.main:app",
        host="127.0.0.1",  # Changed to localhost for testing
        port=8000,
        reload=False,  # Disabled reload for cleaner output
    )

