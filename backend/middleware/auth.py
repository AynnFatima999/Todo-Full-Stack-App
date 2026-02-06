from fastapi import HTTPException, status, Request
from fastapi.security.http import HTTPBearer, HTTPAuthorizationCredentials
from backend.utils.auth import verify_token
from typing import Dict, Any

security = HTTPBearer(auto_error=False)

async def jwt_middleware(request: Request) -> Dict[str, Any]:
    """
    Validate JWT token from Authorization header.
    Returns user information from token payload.
    """
    # Get authorization credentials
    credentials: HTTPAuthorizationCredentials = await security(request)

    if credentials is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Bearer token required",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Verify the token
    token_payload = verify_token(credentials.credentials)

    # Add user info to request state
    request.state.user = {
        "id": token_payload.get("sub"),
        "email": token_payload.get("email"),
        "name": token_payload.get("name"),
        "is_active": token_payload.get("is_active", True),
        "user_id": token_payload.get("user_id", token_payload.get("sub"))  # Added for data isolation
    }

    return token_payload