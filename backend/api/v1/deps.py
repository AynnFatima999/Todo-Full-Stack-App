from fastapi import HTTPException, status, Request
from backend.middleware.auth import jwt_middleware
from typing import Dict, Any


async def get_current_user(request: Request) -> Dict[str, Any]:
    """
    Get the current user from the request using JWT middleware.
    """
    # Use the JWT middleware to validate the token
    await jwt_middleware(request)

    # The middleware should have set the user in request.state
    if not hasattr(request.state, 'user') or request.state.user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not authenticated",
            headers={"WWW-Authenticate": "Bearer"}
        )

    return request.state.user


def get_authenticated_user(request: Request) -> Dict[str, Any]:
    """
    Dependency to get authenticated user, raises 401 if not authenticated.
    """
    if not hasattr(request.state, 'user') or request.state.user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not authenticated",
            headers={"WWW-Authenticate": "Bearer"}
        )
    return request.state.user