"""
Main FastAPI application for the Todo Application - Phase III
Implements the backend API with AI integration
Extends the Phase II backend with AI features
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import create_db_and_tables
from .routes import router as ai_router
from .config import settings
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Create the FastAPI app
app = FastAPI(
    title="Todo Application API - Phase III",
    description="Backend API for the Todo Application - Phase III with AI Integration",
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

# Note: In a real implementation, this would include both Phase II routes (auth, todos, etc.)
# and the new Phase III AI routes. For this example, we'll just include the AI routes,
# with the understanding that the full Phase II routes would also be included.

# Include the Phase III AI routes
app.include_router(ai_router, prefix="/api/v1")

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
    return {"message": "Todo Application API - Phase III Backend with AI Integration"}

@app.get("/health")
async def health_check():
    """
    Health check endpoint
    """
    return {"status": "healthy", "service": "todo-backend-ai-api"}

@app.get("/ready")
async def readiness_check():
    """
    Readiness check endpoint
    """
    # In a real implementation, you might check database connectivity, AI service availability, etc.
    return {"status": "ready", "service": "todo-backend-ai-api"}