import sys
import os
from pathlib import Path

# Add the backend/src directory to the Python path
backend_src = Path(__file__).parent / "backend" / "src"
sys.path.insert(0, str(backend_src))

# Change to the backend src directory
os.chdir(backend_src)

# Now import and run the application
from main import app
import uvicorn

print("Starting AI Todo Chatbot backend server on http://127.0.0.1:8000")
print("Press Ctrl+C to stop the server")

uvicorn.run(
    app,
    host="127.0.0.1",
    port=8000,
    log_level="info"
)