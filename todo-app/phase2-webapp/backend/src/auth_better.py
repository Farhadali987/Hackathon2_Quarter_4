"""
Authentication utilities for verifying Better Auth JWT tokens in the FastAPI backend
"""

from datetime import datetime
from typing import Optional
import uuid
from sqlmodel import Session, select
from fastapi import HTTPException, status, Depends, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
from .models import User
from .database import get_session
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize JWT security schemes
oauth2_scheme = HTTPBearer()

# Get secret keys from environment variables
# Using the same secret as in the auth.py for consistency
SECRET_KEY = os.getenv("BETTER_AUTH_SECRET") or os.getenv("SECRET_KEY", "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7")
ALGORITHM = os.getenv("ALGORITHM", "HS256")


def verify_better_auth_token(token: str) -> dict:
    """
    Verify a Better Auth JWT token and return the payload
    """
    try:
        # Decode the JWT token
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        
        # Extract user information from the token
        user_id = payload.get("userId")
        email = payload.get("email")
        
        if not user_id or not email:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate credentials",
                headers={"WWW-Authenticate": "Bearer"},
            )
            
        token_data = {
            "user_id": user_id,
            "email": email
        }
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return token_data


async def get_current_user(
    request: Request,
    session: Session = Depends(get_session),
    token: str = Depends(oauth2_scheme)
) -> User:
    """
    Get the current user based on the Better Auth JWT token
    """
    # Verify the token and get user info
    token_data = verify_better_auth_token(token.credentials)
    
    # Retrieve the user from the database
    user = session.exec(select(User).where(User.id == uuid.UUID(token_data["user_id"]))).first()

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user


def get_current_active_user(current_user: User = Depends(get_current_user)) -> User:
    """
    Get the current active user (additional check could be added here if needed)
    """
    # Additional checks could be added here (e.g., account activation, suspended status, etc.)
    return current_user