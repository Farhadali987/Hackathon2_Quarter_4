#!/usr/bin/env python
"""
Simple test server to verify the backend is working
"""

import sys
import os
from pathlib import Path

# Add the current directory to the path
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))

print(f"Current working directory: {os.getcwd()}")
print(f"Python executable: {sys.executable}")
print(f"Python version: {sys.version}")

try:
    # Import the main app
    from main import app
    print("✓ Successfully imported app from main.py")
    
    # Import uvicorn
    import uvicorn
    print("✓ Successfully imported uvicorn")
    
    # Try to run the server
    print("\nAttempting to start server on http://127.0.0.1:8000")
    print("Press Ctrl+C to stop the server\n")
    
    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000,
        log_level="info"
    )
    
except Exception as e:
    print(f"✗ Error occurred: {e}")
    import traceback
    traceback.print_exc()