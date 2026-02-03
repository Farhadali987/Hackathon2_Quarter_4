"""
Backend package for the Todo Application
Sets up the Python path for proper imports
"""

import sys
import os

# Add the project root to the Python path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

# Add the backend/src directory to the Python path
backend_src = os.path.dirname(os.path.abspath(__file__))
if backend_src not in sys.path:
    sys.path.insert(0, backend_src)