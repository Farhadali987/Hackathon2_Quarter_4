from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class User:
    """
    Represents a user in the todo application.
    
    This model is introduced in Phase II (Web Application) and used in subsequent phases.
    """
    id: int
    email: str
    username: str
    hashed_password: str
    is_active: bool = True
    is_verified: bool = False
    created_at: datetime = None
    updated_at: Optional[datetime] = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()

    def __str__(self) -> str:
        status = "✓" if self.is_active else "✗"
        return f"{status} [{self.id}] {self.username} ({self.email})"

    def to_dict(self) -> dict:
        """Convert the user to a dictionary representation (without password)."""
        return {
            "id": self.id,
            "email": self.email,
            "username": self.username,
            "is_active": self.is_active,
            "is_verified": self.is_verified,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat() if self.updated_at else None
        }

    @classmethod
    def from_dict(cls, data: dict):
        """Create a User instance from a dictionary."""
        return cls(
            id=data["id"],
            email=data["email"],
            username=data["username"],
            hashed_password=data.get("hashed_password", ""),  # In practice, this would come from DB
            is_active=data.get("is_active", True),
            is_verified=data.get("is_verified", False),
            created_at=datetime.fromisoformat(data["created_at"]) if data.get("created_at") else datetime.now(),
            updated_at=datetime.fromisoformat(data["updated_at"]) if data.get("updated_at") else None
        )