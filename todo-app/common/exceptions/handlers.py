"""Error handling and logging utilities for the todo application."""

import logging
import sys
from enum import Enum
from typing import Optional

from todo_app.common.config.app_config import config


class TodoAppException(Exception):
    """Base exception class for the todo application."""
    
    def __init__(self, message: str, error_code: Optional[str] = None, details: Optional[dict] = None):
        super().__init__(message)
        self.message = message
        self.error_code = error_code
        self.details = details or {}

    def __str__(self):
        if self.error_code:
            return f"[{self.error_code}] {self.message}"
        return self.message


class TodoAppErrorCode(Enum):
    """Enumeration of error codes for the todo application."""
    
    # General errors
    GENERAL_ERROR = "GENERAL_ERROR"
    VALIDATION_ERROR = "VALIDATION_ERROR"
    NOT_FOUND = "NOT_FOUND"
    ALREADY_EXISTS = "ALREADY_EXISTS"
    
    # Task-related errors
    TASK_NOT_FOUND = "TASK_NOT_FOUND"
    INVALID_TASK_DATA = "INVALID_TASK_DATA"
    
    # User-related errors
    USER_NOT_FOUND = "USER_NOT_FOUND"
    INVALID_USER_DATA = "INVALID_USER_DATA"
    AUTHENTICATION_FAILED = "AUTHENTICATION_FAILED"
    AUTHORIZATION_FAILED = "AUTHORIZATION_FAILED"
    
    # Database errors
    DATABASE_CONNECTION_ERROR = "DATABASE_CONNECTION_ERROR"
    DATABASE_QUERY_ERROR = "DATABASE_QUERY_ERROR"
    
    # AI/ML errors
    AI_SERVICE_ERROR = "AI_SERVICE_ERROR"
    INVALID_NLP_INPUT = "INVALID_NLP_INPUT"


class TaskNotFoundException(TodoAppException):
    """Raised when a requested task is not found."""
    
    def __init__(self, task_id: int, details: Optional[dict] = None):
        super().__init__(
            message=f"Task with ID {task_id} not found",
            error_code=TodoAppErrorCode.TASK_NOT_FOUND.value,
            details=details or {"task_id": task_id}
        )


class UserNotFoundException(TodoAppException):
    """Raised when a requested user is not found."""
    
    def __init__(self, user_id: int, details: Optional[dict] = None):
        super().__init__(
            message=f"User with ID {user_id} not found",
            error_code=TodoAppErrorCode.USER_NOT_FOUND.value,
            details=details or {"user_id": user_id}
        )


class InvalidTaskDataException(TodoAppException):
    """Raised when task data is invalid."""
    
    def __init__(self, field: str, value: str, details: Optional[dict] = None):
        super().__init__(
            message=f"Invalid task data for field '{field}': {value}",
            error_code=TodoAppErrorCode.INVALID_TASK_DATA.value,
            details=details or {"field": field, "value": value}
        )


class InvalidUserDataException(TodoAppException):
    """Raised when user data is invalid."""
    
    def __init__(self, field: str, value: str, details: Optional[dict] = None):
        super().__init__(
            message=f"Invalid user data for field '{field}': {value}",
            error_code=TodoAppErrorCode.INVALID_USER_DATA.value,
            details=details or {"field": field, "value": value}
        )


class AuthenticationFailedException(TodoAppException):
    """Raised when authentication fails."""
    
    def __init__(self, details: Optional[dict] = None):
        super().__init__(
            message="Authentication failed",
            error_code=TodoAppErrorCode.AUTHENTICATION_FAILED.value,
            details=details or {}
        )


class AuthorizationFailedException(TodoAppException):
    """Raised when authorization fails."""
    
    def __init__(self, details: Optional[dict] = None):
        super().__init__(
            message="Authorization failed",
            error_code=TodoAppErrorCode.AUTHORIZATION_FAILED.value,
            details=details or {}
        )


def setup_logging():
    """Set up logging configuration for the application."""
    # Create a custom logger
    logger = logging.getLogger("todo_app")
    logger.setLevel(config.log_level.upper())

    # Create handlers
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(config.log_level.upper())

    # Create formatters and add it to handlers
    formatter = logging.Formatter(config.log_format)
    console_handler.setFormatter(formatter)

    # Add handlers to the logger
    logger.addHandler(console_handler)

    # Prevent propagation to root logger to avoid duplicate logs
    logger.propagate = False

    return logger


def get_logger(name: str) -> logging.Logger:
    """Get a logger instance with the specified name."""
    logger = logging.getLogger(f"todo_app.{name}")
    if not logger.handlers:
        # If no handlers are configured, set up default logging
        setup_logging()
    return logger


def log_exception(logger: logging.Logger, exc: Exception, context: str = ""):
    """Log an exception with context."""
    logger.exception(f"Exception occurred in {context}: {str(exc)}")


def validate_and_log(logger: logging.Logger, condition: bool, message: str, level: str = "error"):
    """Validate a condition and log if it fails."""
    if not condition:
        if level.lower() == "warning":
            logger.warning(message)
        elif level.lower() == "info":
            logger.info(message)
        else:
            logger.error(message)
        return False
    return True