"""Configuration management system for the todo application."""

import os
from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class Config:
    """Base configuration class with default values."""
    
    # Application settings
    app_name: str = "Todo Application"
    debug: bool = False
    environment: str = "development"
    version: str = "1.0.0"
    
    # Database settings
    database_url: str = "sqlite:///./todo_app.db"
    database_pool_size: int = 5
    database_pool_overflow: int = 10
    
    # Authentication settings
    auth_secret: str = "your-secret-key-change-in-production"
    auth_algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    refresh_token_expire_days: int = 7
    
    # API settings
    api_prefix: str = "/api/v1"
    allowed_origins: List[str] = field(default_factory=lambda: ["*"])
    
    # AI settings
    openai_api_key: str = ""
    openai_model: str = "gpt-3.5-turbo"
    
    # Dapr settings
    dapr_http_port: int = 3500
    dapr_grpc_port: int = 50001
    dapr_app_id: str = "todo-app"
    
    # Redis settings
    redis_host: str = "localhost"
    redis_port: int = 6379
    redis_db: int = 0
    
    # Logging settings
    log_level: str = "INFO"
    log_format: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    # Feature flags
    enable_ai_features: bool = False
    enable_voice_commands: bool = False
    enable_urdu_support: bool = False
    
    def __post_init__(self):
        """Load configuration from environment variables after initialization."""
        self.load_from_env()
    
    def load_from_env(self):
        """Load configuration values from environment variables."""
        # Application settings
        self.app_name = os.getenv("APP_NAME", self.app_name)
        self.debug = os.getenv("DEBUG", str(self.debug)).lower() == "true"
        self.environment = os.getenv("ENVIRONMENT", self.environment)
        self.version = os.getenv("VERSION", self.version)
        
        # Database settings
        self.database_url = os.getenv("DATABASE_URL", self.database_url)
        self.database_pool_size = int(os.getenv("DATABASE_POOL_SIZE", self.database_pool_size))
        self.database_pool_overflow = int(os.getenv("DATABASE_POOL_OVERFLOW", self.database_pool_overflow))
        
        # Authentication settings
        self.auth_secret = os.getenv("AUTH_SECRET", self.auth_secret)
        self.auth_algorithm = os.getenv("AUTH_ALGORITHM", self.auth_algorithm)
        self.access_token_expire_minutes = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", self.access_token_expire_minutes))
        self.refresh_token_expire_days = int(os.getenv("REFRESH_TOKEN_EXPIRE_DAYS", self.refresh_token_expire_days))
        
        # API settings
        self.api_prefix = os.getenv("API_PREFIX", self.api_prefix)
        allowed_origins_env = os.getenv("ALLOWED_ORIGINS")
        if allowed_origins_env:
            self.allowed_origins = [origin.strip() for origin in allowed_origins_env.split(",")]
        
        # AI settings
        self.openai_api_key = os.getenv("OPENAI_API_KEY", self.openai_api_key)
        self.openai_model = os.getenv("OPENAI_MODEL", self.openai_model)
        
        # Dapr settings
        self.dapr_http_port = int(os.getenv("DAPR_HTTP_PORT", self.dapr_http_port))
        self.dapr_grpc_port = int(os.getenv("DAPR_GRPC_PORT", self.dapr_grpc_port))
        self.dapr_app_id = os.getenv("DAPR_APP_ID", self.dapr_app_id)
        
        # Redis settings
        self.redis_host = os.getenv("REDIS_HOST", self.redis_host)
        self.redis_port = int(os.getenv("REDIS_PORT", self.redis_port))
        self.redis_db = int(os.getenv("REDIS_DB", self.redis_db))
        
        # Logging settings
        self.log_level = os.getenv("LOG_LEVEL", self.log_level)
        
        # Feature flags
        self.enable_ai_features = os.getenv("ENABLE_AI_FEATURES", str(self.enable_ai_features)).lower() == "true"
        self.enable_voice_commands = os.getenv("ENABLE_VOICE_COMMANDS", str(self.enable_voice_commands)).lower() == "true"
        self.enable_urdu_support = os.getenv("ENABLE_URDU_SUPPORT", str(self.enable_urdu_support)).lower() == "true"


@dataclass
class DevelopmentConfig(Config):
    """Development environment configuration."""
    debug: bool = True
    environment: str = "development"
    database_url: str = "sqlite:///./todo_app_dev.db"
    log_level: str = "DEBUG"


@dataclass
class ProductionConfig(Config):
    """Production environment configuration."""
    debug: bool = False
    environment: str = "production"
    log_level: str = "WARNING"
    
    def __post_init__(self):
        """Validate required production settings."""
        super().__post_init__()
        if self.auth_secret == "your-secret-key-change-in-production":
            raise ValueError("AUTH_SECRET must be set in production environment")


@dataclass
class TestingConfig(Config):
    """Testing environment configuration."""
    debug: bool = True
    environment: str = "testing"
    database_url: str = "sqlite:///:memory:"
    auth_secret: str = "test-secret-key"
    log_level: str = "WARNING"


def get_config() -> Config:
    """Get the appropriate configuration based on the environment."""
    env = os.getenv("ENVIRONMENT", "development").lower()
    
    if env == "production":
        return ProductionConfig()
    elif env == "testing":
        return TestingConfig()
    else:
        return DevelopmentConfig()


# Global configuration instance
config = get_config()