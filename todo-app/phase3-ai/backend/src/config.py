"""
Configuration management for Phase III Todo AI Chatbot backend.
Loads environment variables and validates settings.
"""

from pydantic_settings import BaseSettings
from typing import Optional
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # Database Configuration
    database_url: str
    database_pool_size: int = 10
    database_max_overflow: int = 20

    # OpenAI Configuration
    openai_api_key: str
    openai_model: str = "gpt-4-turbo-preview"
    openai_max_tokens: int = 4000

    # Better Auth Configuration
    better_auth_secret: str
    better_auth_issuer: str
    better_auth_audience: str

    # Application Configuration
    app_env: str = "development"
    log_level: str = "DEBUG"
    cors_origins: str = "http://localhost:3000,http://localhost:3001,http://localhost:3002,http://localhost:3003,http://127.0.0.1:3000,http://127.0.0.1:3001,http://127.0.0.1:3002,http://127.0.0.1:3003"

    # MCP Server Configuration
    mcp_server_url: str = "http://localhost:8001"

    class Config:
        env_file = ".env"
        case_sensitive = False


# Global settings instance
print("Loading settings...")
print(f"DATABASE_URL environment variable: {os.getenv('DATABASE_URL')}")
settings = Settings()
print(f"Settings loaded. Database URL: {settings.database_url}")
