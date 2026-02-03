"""
Authentication and security utilities for the Todo Application
Implements JWT-based authentication as specified
"""

from datetime import datetime, timedelta
from typing import Optional
import uuid
from sqlmodel import Session, select
from fastapi import HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from passlib.context import CryptContext
from jose import JWTError, jwt
from .models import User
from .schemas import TokenData
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize password hashing context
pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto", pbkdf2_sha256__default_rounds=24000)

# Initialize JWT security schemes
oauth2_scheme = HTTPBearer()

# Get secret keys from environment variables
SECRET_KEY = os.getenv("BETTER_AUTH_SECRET") or os.getenv("SECRET_KEY", "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a plain password against a hashed password
    """
    return pwd_context.verify(plain_password, hashed_password)



def get_password_hash(password: str) -> str:
    """
    Generate a hash for a plain password, truncating if longer than 72 bytes
    """
    # Bcrypt has a 72-byte password length limit
    # Truncate the password if it exceeds this limit
    password_bytes = password.encode('utf-8')
    if len(password_bytes) > 72:
        # Truncate to 72 bytes while preserving character boundaries
        truncated = password_bytes[:72].decode('utf-8', errors='ignore')
        # Ensure the truncated password is not empty
        if not truncated:
            truncated = password[:72]  # Fallback to character truncation
    else:
        truncated = password

    # Attempt to hash with bcrypt, with fallback handling
    try:
        return pwd_context.hash(truncated)
    except Exception as e:
        # If bcrypt fails, try to manually enforce the 72-character limit
        if len(truncated) > 72:
            truncated = truncated[:72]
        return pwd_context.hash(truncated)


def authenticate_user(session: Session, email: str, password: str) -> Optional[User]:
    """
    Authenticate a user by email and password
    """
    user = session.exec(select(User).where(User.email == email)).first()
    if not user or not verify_password(password, user.password_hash):
        return None
    return user


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """
    Create a JWT access token
    """
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def verify_access_token(token: str) -> TokenData:
    """
    Verify a JWT access token and return the token data
    """
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate credentials",
                headers={"WWW-Authenticate": "Bearer"},
            )
        token_data = TokenData(email=email)
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return token_data


async def get_current_user(
    token: HTTPAuthorizationCredentials = Depends(oauth2_scheme),
    session: Session = Depends(lambda: None)  # This will be injected by FastAPI
) -> User:
    """
    Get the current user based on the JWT token
    """
    from .database import get_session

    # If session is None, get it from the database
    if session is None:
        session = next(get_session())

    token_data = verify_access_token(token.credentials)
    user = session.exec(select(User).where(User.email == token_data.email)).first()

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

