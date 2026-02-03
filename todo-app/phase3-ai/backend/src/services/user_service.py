"""
User Service for the Todo Application
Implements all the user-related business logic
"""

from sqlmodel import Session, select
from typing import Optional
from datetime import datetime
from uuid import UUID
from models import User
from schemas import UserCreate, UserUpdate


class UserService:
    """
    Service class for user-related operations
    """

    @staticmethod
    def create_user(session: Session, user_create: UserCreate) -> User:
        """
        Create a new user
        """
        user = User(
            email=user_create.email,
            name=user_create.name
        )
        session.add(user)
        session.commit()
        session.refresh(user)
        return user

    @staticmethod
    def get_user_by_email(session: Session, email: str) -> Optional[User]:
        """
        Get a user by email
        """
        return session.exec(select(User).where(User.email == email)).first()

    @staticmethod
    def get_user_by_id(session: Session, user_id: UUID) -> Optional[User]:
        """
        Get a user by ID
        """
        return session.exec(select(User).where(User.id == user_id)).first()

    @staticmethod
    def update_user(session: Session, user_id: UUID, user_update: UserUpdate) -> Optional[User]:
        """
        Update a user's information
        """
        user = session.exec(select(User).where(User.id == user_id)).first()
        if not user:
            return None

        # Update fields if provided
        if user_update.name is not None:
            user.name = user_update.name
        if user_update.email is not None:
            user.email = user_update.email

        user.updated_at = datetime.utcnow()
        session.add(user)
        session.commit()
        session.refresh(user)
        return user