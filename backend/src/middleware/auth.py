from fastapi import Request, HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Dict, Optional
from src.utils.auth import verify_token
from src.models.user import UserRead
from sqlmodel import Session, select
from src.database.session import get_session

security = HTTPBearer()

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security), session: Session = Depends(get_session)) -> UserRead:
    """
    Get the current user from the token in the request.
    """
    token = credentials.credentials
    payload = verify_token(token)

    # Extract user information from token
    user_id = payload.get("sub")
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Fetch the complete user object from the database to ensure all required fields are present
    from src.models.user import User
    user_record = session.exec(select(User).where(User.id == user_id)).first()
    
    if not user_record:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Convert the database user record to UserRead model
    user = UserRead(
        id=user_record.id,
        email=user_record.email,
        name=user_record.name,
        is_active=user_record.is_active,
        created_at=user_record.created_at,
        updated_at=user_record.updated_at
    )

    return user

def get_user_id_from_token(token: str) -> str:
    """
    Extract user ID from a token.
    """
    payload = verify_token(token)
    user_id = payload.get("sub")
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user_id

def require_same_user_or_admin(current_user: UserRead = Depends(get_current_user)):
    """
    Verify that the current user is the same as the resource owner or is an admin.
    This is a simplified version - in a real application you'd have more complex authorization logic.
    """
    # This function can be extended to check if the user is admin
    # For now, it just returns the current user
    return current_user