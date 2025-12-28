"""
Configuration settings for the Todo Application Phase V backend
Uses environment variables for configuration with Dapr and Kafka settings
"""

import os
from typing import Optional


class Settings:
    """
    Application settings loaded from environment variables
    """
    app_name: str = os.getenv("APP_NAME", "Todo Application API - Phase V")
    database_url: str = os.getenv("DATABASE_URL", "postgresql://user:password@localhost/todo_app_db")
    secret_key: str = os.getenv("SECRET_KEY", "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7")
    algorithm: str = os.getenv("ALGORITHM", "HS256")
    access_token_expire_minutes: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))
    
    # Redis settings for caching (optional)
    redis_url: Optional[str] = os.getenv("REDIS_URL", None)
    
    # AI service settings
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "your-openai-api-key-here")
    
    # Frontend URL for CORS (in production, set this appropriately)
    frontend_url: str = os.getenv("FRONTEND_URL", "http://localhost:3000")
    
    # AI Configuration
    ai_model: str = os.getenv("AI_MODEL", "gpt-3.5-turbo")  # Default AI model
    ai_temperature: float = float(os.getenv("AI_TEMPERATURE", "0.3"))  # Creativity setting
    max_context_length: int = int(os.getenv("MAX_CONTEXT_LENGTH", "4096"))  # Max tokens for context
    
    # Dapr Configuration
    dapr_http_endpoint: str = os.getenv("DAPR_HTTP_ENDPOINT", "http://localhost:3500")
    dapr_grpc_endpoint: str = os.getenv("DAPR_GRPC_ENDPOINT", "localhost:50001")
    dapr_app_id: str = os.getenv("DAPR_APP_ID", "todo-backend")
    
    # Kafka Configuration
    kafka_brokers: str = os.getenv("KAFKA_BROKERS", "localhost:9092")
    kafka_todo_events_topic: str = os.getenv("KAFKA_TODO_EVENTS_TOPIC", "todo-events")
    kafka_todo_commands_topic: str = os.getenv("KAFKA_TODO_COMMANDS_TOPIC", "todo-commands")
    
    # Event Store Configuration
    event_store_type: str = os.getenv("EVENT_STORE_TYPE", "dapr-statestore")  # Could be 'kafka', 'postgres', etc.


settings = Settings()