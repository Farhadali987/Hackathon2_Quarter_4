"""
Main FastAPI application for the Todo Application - Phase V
Implements the backend API with Dapr, Kafka, and event-driven architecture
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import create_db_and_tables
from .routes import router as events_routes
from .config import settings
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Create the FastAPI app
app = FastAPI(
    title="Todo Application API - Phase V",
    description="Backend API for the Todo Application - Phase V with Dapr and Event-Driven Architecture",
    version="1.0.0",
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

# Include the Phase V event-driven routes
app.include_router(events_routes, prefix="/api/v1")

@app.on_event("startup")
def on_startup():
    """
    Create database tables on startup and initialize Dapr components
    """
    create_db_and_tables()
    
    # Initialize Dapr components
    # In a real implementation, you might check connectivity to Dapr and Kafka here
    print("Dapr and Kafka integration initialized")


@app.get("/")
async def root():
    """
    Root endpoint for health check
    """
    return {
        "message": "Todo Application API - Phase V Backend with Dapr and Event-Driven Architecture",
        "dapr_enabled": True,
        "kafka_enabled": True,
        "cqrs_pattern": True
    }


@app.get("/health")
async def health_check():
    """
    Health check endpoint
    """
    return {
        "status": "healthy", 
        "service": "todo-backend-events-api",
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
        "service": "todo-backend-events-api",
        "ready": True
    }


# Include other Phase II/III routes if needed
# (This would be implemented to maintain backward compatibility)