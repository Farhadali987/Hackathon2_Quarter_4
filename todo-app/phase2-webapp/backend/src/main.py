"""
Main FastAPI application for the Todo Application - Phase II
Implements the backend API with all required functionality
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import create_db_and_tables
from .routes import router as api_router
from .config import settings
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Create the FastAPI app
app = FastAPI(
    title="Todo Application API",
    description="Backend API for the Todo Application - Phase II",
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

# Include the API router
app.include_router(api_router, prefix="/api/v1")

@app.on_event("startup")
def on_startup():
    """
    Create database tables on startup
    """
    create_db_and_tables()

@app.get("/")
async def root():
    """
    Root endpoint for health check
    """
    return {"message": "Todo Application API - Phase II Backend"}

@app.get("/health")
async def health_check():
    """
    Health check endpoint
    """
    return {"status": "healthy", "service": "todo-backend-api"}

@app.get("/ready")
async def readiness_check():
    """
    Readiness check endpoint
    """
    # In a real implementation, you might check database connectivity, etc.
    return {"status": "ready", "service": "todo-backend-api"}