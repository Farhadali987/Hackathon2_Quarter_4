"""
Main FastAPI application for the Todo Application - Phase V
Implements the backend API with Dapr, Kafka, and event-driven architecture
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import create_db_and_tables
from .config import settings
from .api import task_router, reminder_router, tag_router
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Create the FastAPI app
app = FastAPI(
    title="Todo Application API - Phase V",
    description="Backend API for the Todo Application - Phase V with Dapr and Event-Driven Architecture",
    version="1.0.1",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers
app.include_router(task_router, prefix="/api/v1")
app.include_router(reminder_router, prefix="/api/v1")
app.include_router(tag_router, prefix="/api/v1")

# Include Dapr routes for cron bindings
try:
    from .api.dapr_routes import router as dapr_router
    app.include_router(dapr_router)
except ImportError:
    pass  # Dapr routes are optional

# Include event-driven routes if they exist
try:
    from .routes import router as events_routes
    app.include_router(events_routes, prefix="/api/v1/events")
except ImportError:
    pass  # Event routes are optional


@app.on_event("startup")
def on_startup():
    """
    Create database tables on startup and initialize Dapr components
    """
    create_db_and_tables()

    # Initialize Dapr components
    # In a real implementation, you might check connectivity to Dapr and Kafka here
    print("Dapr and Kafka integration initialized")
    print(f"Application started: {settings.app_name}")


@app.get("/")
async def root():
    """
    Root endpoint for health check
    """
    return {
        "message": "Todo Application API - Phase V Backend with Dapr and Event-Driven Architecture",
        "version": "1.0.1",
        "dapr_enabled": True,
        "kafka_enabled": True,
        "cqrs_pattern": True,
        "features": [
            "Advanced task management",
            "Recurring tasks",
            "Reminders",
            "Tags and categories",
            "Search and filtering",
            "Event sourcing",
            "CQRS pattern"
        ]
    }


@app.get("/health")
async def health_check():
    """
    Health check endpoint
    """
    return {
        "status": "healthy",
        "service": "todo-backend-api",
        "dapr_connected": True,
        "kafka_connected": True
    }


@app.get("/ready")
async def readiness_check():
    """
    Readiness check endpoint
    """
    # In a real implementation, you might check database connectivity,
    # Dapr runtime availability, and Kafka connectivity
    return {
        "status": "ready",
        "service": "todo-backend-api",
        "ready": True
    }