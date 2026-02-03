"""Date and time utilities for the todo application."""

from datetime import datetime, timedelta
from typing import Optional


def now() -> datetime:
    """Get the current datetime."""
    return datetime.now()


def utc_now() -> datetime:
    """Get the current UTC datetime."""
    return datetime.utcnow()


def add_days(dt: datetime, days: int) -> datetime:
    """Add days to a datetime."""
    return dt + timedelta(days=days)


def add_hours(dt: datetime, hours: int) -> datetime:
    """Add hours to a datetime."""
    return dt + timedelta(hours=hours)


def add_minutes(dt: datetime, minutes: int) -> datetime:
    """Add minutes to a datetime."""
    return dt + timedelta(minutes=minutes)


def is_past(dt: datetime) -> bool:
    """Check if a datetime is in the past."""
    return dt < now()


def is_future(dt: datetime) -> bool:
    """Check if a datetime is in the future."""
    return dt > now()


def is_today(dt: datetime) -> bool:
    """Check if a datetime is today."""
    return dt.date() == now().date()


def is_same_day(dt1: datetime, dt2: datetime) -> bool:
    """Check if two datetimes are on the same day."""
    return dt1.date() == dt2.date()


def format_relative_time(dt: datetime) -> str:
    """Format a datetime as a relative time string (e.g., '2 hours ago')."""
    now_dt = now()
    diff = now_dt - dt
    
    seconds = diff.total_seconds()
    
    if seconds < 60:
        return f"{int(seconds)} seconds ago"
    elif seconds < 3600:
        minutes = int(seconds / 60)
        return f"{minutes} minute{'s' if minutes != 1 else ''} ago"
    elif seconds < 86400:
        hours = int(seconds / 3600)
        return f"{hours} hour{'s' if hours != 1 else ''} ago"
    else:
        days = int(seconds / 86400)
        return f"{days} day{'s' if days != 1 else ''} ago"


def parse_iso_datetime(iso_str: str) -> Optional[datetime]:
    """Parse an ISO format datetime string."""
    try:
        return datetime.fromisoformat(iso_str.replace('Z', '+00:00'))
    except ValueError:
        return None


def format_iso_datetime(dt: datetime) -> str:
    """Format a datetime as an ISO format string."""
    return dt.isoformat()


def get_start_of_day(dt: datetime) -> datetime:
    """Get the start of the day for a datetime."""
    return dt.replace(hour=0, minute=0, second=0, microsecond=0)


def get_end_of_day(dt: datetime) -> datetime:
    """Get the end of the day for a datetime."""
    return dt.replace(hour=23, minute=59, second=59, microsecond=999999)


def get_next_weekday(dt: datetime, weekday: int) -> datetime:
    """
    Get the next occurrence of a specific weekday.
    
    weekday: 0=Monday, 1=Tuesday, ..., 6=Sunday
    """
    days_ahead = weekday - dt.weekday()
    if days_ahead <= 0:  # Target day already happened this week
        days_ahead += 7
    return dt + timedelta(days_ahead)


def get_next_occurrence(dt: datetime, target_hour: int, target_minute: int = 0) -> datetime:
    """Get the next occurrence of a specific time of day."""
    next_dt = dt.replace(hour=target_hour, minute=target_minute, second=0, microsecond=0)
    if next_dt <= dt:
        next_dt = add_days(next_dt, 1)
    return next_dt