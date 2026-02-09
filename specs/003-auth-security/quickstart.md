# Quickstart Guide: Todo Web App — Authentication & Security

## Overview

This guide provides step-by-step instructions for implementing Better Auth-based authentication in the Todo Web App, following the security requirements and architecture patterns defined in the specifications.

## Prerequisites

- Node.js 18+ (for frontend)
- Python 3.11+ (for backend)
- Better Auth 0.0.1-beta.13 (already installed in frontend)
- FastAPI with appropriate authentication middleware capabilities
- Neon Serverless PostgreSQL database

## Setup Steps

### 1. Configure Better Auth in Frontend

First, set up Better Auth in the Next.js application:

```typescript
// frontend/src/lib/better-auth.ts
import { betterAuth } from "better-auth";
import { jwt } from "better-auth/plugins";

export const auth = betterAuth({
  secret: process.env.BETTER_AUTH_SECRET || "your-secret-key-change-in-production",
  plugins: [
    jwt({
      expiresIn: "7d", // Set token expiry to 7 days as required
    }),
  ],
});
```

Configure the Next.js middleware to protect routes:

```typescript
// frontend/middleware.ts
import { authMiddleware } from "better-auth/server";

export const middleware = authMiddleware({
  matcher: ["/dashboard/:path*", "/api/protected/:path*"], // Define protected routes
});

export const config = {
  matcher: ["/dashboard/:path*", "/api/protected/:path*"],
};
```

### 2. Update Frontend Authentication Client

Replace the current custom auth implementation in `frontend/src/app/lib/auth.ts`:

```typescript
// frontend/src/app/lib/auth.ts
import { auth } from '../lib/better-auth';

// Use Better Auth client functions
export const signUp = async (email: string, password: string, name: string) => {
  return await auth.signUp.email({
    email,
    password,
    name,
    callbackURL: "/dashboard",
  });
};

export const signIn = async (email: string, password: string) => {
  return await auth.signIn.email({
    email,
    password,
    callbackURL: "/dashboard",
  });
};

export const signOut = async () => {
  return await auth.signOut();
};

// Get current session
export const getCurrentSession = async () => {
  return await auth.getSession();
};
```

### 3. Backend Token Validation Setup

Create a token validation utility in the backend:

```python
# backend/src/utils/better_auth_validator.py
import httpx
from typing import Dict, Any, Optional
from fastapi import HTTPException, status
import os

BETTER_AUTH_URL = os.getenv("BETTER_AUTH_URL", "http://localhost:3000/api/auth")  # Adjust to your frontend URL
BETTER_AUTH_COOKIE_NAME = "__Secure-authjs.session-token"

async def validate_better_auth_token(token: str) -> Optional[Dict[str, Any]]:
    """
    Validate a Better Auth JWT token by calling the session endpoint.
    """
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{BETTER_AUTH_URL}/session",
                headers={
                    "Authorization": f"Bearer {token}",
                    "Cookie": f"{BETTER_AUTH_COOKIE_NAME}={token}"
                }
            )

            if response.status_code == 200:
                return response.json()
            else:
                return None
    except Exception:
        return None
```

### 4. Update Backend Middleware

Replace the current JWT middleware in `backend/middleware/auth.py`:

```python
# backend/middleware/auth.py
from fastapi import HTTPException, status, Request
from fastapi.security.http import HTTPBearer, HTTPAuthorizationCredentials
from typing import Dict, Any
from src.utils.better_auth_validator import validate_better_auth_token

security = HTTPBearer(auto_error=False)

async def better_auth_middleware(request: Request) -> Dict[str, Any]:
    """
    Validate Better Auth JWT token from Authorization header.
    Returns user information from token payload.
    """
    # Get authorization credentials
    credentials: HTTPAuthorizationCredentials = await security(request)

    if credentials is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Better Auth token required",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Validate the Better Auth token
    user_info = await validate_better_auth_token(credentials.credentials)

    if not user_info:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired Better Auth token",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Add user info to request state
    request.state.user = {
        "id": user_info["user"]["id"],
        "email": user_info["user"]["email"],
        "user_id": user_info["user"]["id"]  # Use for data isolation
    }

    return user_info
```

### 5. Update API Dependencies

Modify `backend/api/v1/deps.py` to use Better Auth validation:

```python
# backend/api/v1/deps.py
from fastapi import HTTPException, status, Request
from backend.middleware.auth import better_auth_middleware

async def get_current_user(request: Request):
    """
    Get the current user from the request using Better Auth middleware.
    """
    # Use the Better Auth middleware to validate the token
    await better_auth_middleware(request)

    # The middleware should have set the user in request.state
    if not hasattr(request.state, 'user') or request.state.user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not authenticated",
            headers={"WWW-Authenticate": "Bearer"}
        )

    return request.state.user


def get_authenticated_user(request: Request):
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
```

### 6. Update Frontend Protected Route Component

Replace the current ProtectedRoute in `frontend/src/app/providers/ProtectedRoute.tsx`:

```typescript
// frontend/src/app/providers/ProtectedRoute.tsx
'use client';

import { useAuth } from 'better-auth/react';
import { useEffect } from 'react';
import { useRouter } from 'next/navigation';

interface ProtectedRouteProps {
  children: React.ReactNode;
  fallbackRedirect?: string;
}

export default function ProtectedRoute({
  children,
  fallbackRedirect = '/login'
}: ProtectedRouteProps) {
  const { data: session, isPending } = useAuth();
  const router = useRouter();

  useEffect(() => {
    if (!isPending && !session) {
      router.push(fallbackRedirect);
    }
  }, [isPending, session, router, fallbackRedirect]);

  if (isPending) {
    return <div>Loading...</div>;
  }

  if (!session) {
    return null; // Will be redirected by useEffect
  }

  return <>{children}</>;
}
```

### 7. Environment Variables

Update your environment configuration to include Better Auth settings:

```bash
# .env (for both frontend and backend)
BETTER_AUTH_SECRET=your-super-secret-key-here-32-characters-at-least
NEXTAUTH_URL=http://localhost:3000
BETTER_AUTH_URL=http://localhost:3000/api/auth
```

### 8. Testing the Implementation

1. Start the Better Auth server in the frontend
2. Verify that the backend can validate Better Auth tokens
3. Test registration and login flows
4. Confirm that protected API endpoints properly validate tokens
5. Ensure data isolation between users works correctly

## Next Steps

1. Test the complete authentication flow (registration, login, protected API access)
2. Verify that JWT tokens expire after 7 days
3. Ensure that users can only access their own tasks
4. Perform security testing to confirm unauthorized access prevention
5. Update any additional frontend pages to use the new authentication system