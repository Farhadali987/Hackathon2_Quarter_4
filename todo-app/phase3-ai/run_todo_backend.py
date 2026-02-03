#!/usr/bin/env python
"""
Script to run the AI Todo Chatbot backend server on port 8000
"""

import sys
import os
from pathlib import Path

# Add the backend/src directory to the Python path
src_dir = Path(__file__).parent / "backend" / "src"
sys.path.insert(0, str(src_dir))

# Change to the src directory
os.chdir(src_dir)

print("Starting AI Todo Chatbot backend server on port 8000...")
print(f"Current working directory: {os.getcwd()}")

try:
    # Import the main app
    from main import app
    print("✓ Successfully imported the FastAPI app")
    
    # Import uvicorn
    import uvicorn
    print("✓ Successfully imported uvicorn")
    
    # Start the server
    print("✓ Starting server on http://127.0.0.1:8000")
    print("✓ Server is running. Press Ctrl+C to stop.")
    print("✓ API documentation available at http://127.0.0.1:8000/docs")
    
    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000,
        log_level="info",
        reload=False  # Disable reload for cleaner production output
    )
    
except ImportError as e:
    print(f"✗ Import error: {e}")
    import traceback
    traceback.print_exc()
except Exception as e:
    print(f"✗ Error running server: {e}")
    import traceback
    traceback.print_exc()

