"""
Main FastAPI application for the AI Todo Chatbot
This is a standalone version that can be run directly
"""

import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.src.database import create_db_and_tables
from backend.src.routes import router as api_router
from backend.src.config import settings
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Create the FastAPI app
app = FastAPI(
    title="AI Todo Chatbot API",
    description="Backend API for the AI Todo Chatbot Application - Phase III",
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

# Include the API router
app.include_router(api_router, prefix="/api")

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
    return {"message": "AI Todo Chatbot Application API - Phase III Backend"}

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


if __name__ == "__main__":
    import uvicorn
    print("Starting AI Todo Chatbot backend server on http://127.0.0.1:8000")
    print("Press Ctrl+C to stop the server")
    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000,
        log_level="info"
    )