"""
Better Auth JWT validation middleware.
"""

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
from uuid import UUID

from config import settings


security = HTTPBearer()


async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> UUID:
    """
    Validate JWT token and extract user_id.
    
    Args:
        credentials: HTTP Bearer token
        
    Returns:
        UUID: User ID from JWT claims
        
    Raises:
        HTTPException: If token is invalid or missing
    """
    try:
        payload = jwt.decode(
            credentials.credentials,
            settings.better_auth_secret,
            algorithms=["HS256"],
            audience=settings.better_auth_audience,
            issuer=settings.better_auth_issuer
        )
        user_id = UUID(payload.get("sub"))
        if user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid authentication token"
            )
        return user_id
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication token"
        )
