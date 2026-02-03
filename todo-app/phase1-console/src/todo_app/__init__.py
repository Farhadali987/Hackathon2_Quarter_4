"""
Todo Console Application - Phase I Implementation

This is a simple console-based todo application with in-memory storage.
It implements the core functionality specified in the project specifications.
"""

# Export key classes and functions
from .models import Task
from .storage import InMemoryStorage
from .cli import CLI

__all__ = ['Task', 'InMemoryStorage', 'CLI']