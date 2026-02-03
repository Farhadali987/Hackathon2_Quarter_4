"""Shared utilities for the todo application."""

import re
from datetime import datetime
from typing import Any, Dict, List, Optional


def validate_email(email: str) -> bool:
    """Validate email format using regex."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_username(username: str) -> bool:
    """Validate username format (3-50 chars, alphanumeric with underscores/hyphens)."""
    if len(username) < 3 or len(username) > 50:
        return False
    pattern = r'^[a-zA-Z0-9_-]+$'
    return re.match(pattern, username) is not None


def validate_task_title(title: str) -> bool:
    """Validate task title (1-200 chars)."""
    return 1 <= len(title) <= 200


def validate_task_description(description: str) -> bool:
    """Validate task description (0-1000 chars)."""
    return 0 <= len(description) <= 1000


def sanitize_input(text: str) -> str:
    """Sanitize user input by stripping whitespace and normalizing."""
    return text.strip()


def format_datetime(dt: datetime, fmt: str = "%Y-%m-%d %H:%M:%S") -> str:
    """Format datetime object to string."""
    return dt.strftime(fmt)


def parse_datetime(date_str: str, fmt: str = "%Y-%m-%d %H:%M:%S") -> Optional[datetime]:
    """Parse datetime string to datetime object."""
    try:
        return datetime.strptime(date_str, fmt)
    except ValueError:
        return None


def truncate_text(text: str, max_length: int = 50) -> str:
    """Truncate text to max_length and add ellipsis if truncated."""
    if len(text) <= max_length:
        return text
    return text[:max_length-3] + "..."


def deep_merge_dicts(base: Dict[Any, Any], override: Dict[Any, Any]) -> Dict[Any, Any]:
    """Deep merge two dictionaries, with override taking precedence."""
    result = base.copy()
    
    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = deep_merge_dicts(result[key], value)
        else:
            result[key] = value
    
    return result


def chunk_list(lst: List[Any], chunk_size: int) -> List[List[Any]]:
    """Split a list into chunks of specified size."""
    return [lst[i:i + chunk_size] for i in range(0, len(lst), chunk_size)]


def pluralize(count: int, singular: str, plural: str = None) -> str:
    """Return the appropriate singular or plural form based on count."""
    if count == 1:
        return singular
    return plural or singular + "s"


def generate_id(items: List[Any]) -> int:
    """Generate a new ID based on the highest existing ID in the list."""
    if not items:
        return 1
    return max([getattr(item, 'id', 0) for item in items]) + 1