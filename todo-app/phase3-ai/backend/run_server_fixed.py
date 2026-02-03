import sys
import os
from pathlib import Path

# Add the backend directory to the Python path
backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

# Also add src to the path to allow direct imports
src_dir = backend_dir / "src"
sys.path.insert(0, str(src_dir))

# Now import and run the app
from src.main import app
import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        reload=True,
        reload_dirs=[str(src_dir)]
    )
