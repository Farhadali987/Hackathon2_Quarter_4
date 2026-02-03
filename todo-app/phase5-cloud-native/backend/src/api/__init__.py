"""
API package for Phase V
Exports all API routers
"""

from .task_routes import router as task_router
from .reminder_routes import router as reminder_router
from .tag_routes import router as tag_router
from .dapr_routes import router as dapr_router

__all__ = [
    "task_router",
    "reminder_router",
    "tag_router",
    "dapr_router",
]
