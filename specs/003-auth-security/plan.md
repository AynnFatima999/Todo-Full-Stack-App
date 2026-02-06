# Implementation Plan: Todo Web App — Authentication & Security

**Branch**: `003-auth-security` | **Date**: 2026-02-06 | **Spec**: [specs/003-auth-security/spec.md](C:\Users\acer\Todo-Full-Stack-App\specs\003-auth-security\spec.md)

**Input**: Feature specification from `/specs/[###-feature-name]/spec.md`

## Summary

Implement secure authentication for the Todo web application using Better Auth for frontend and a JWT-compliant backend authentication system. The system will issue JWT tokens with 7-day expiry, enforce user data isolation, and provide proper authentication on all API endpoints. This approach balances compliance with practical implementation considerations.

## Technical Context

**Language/Version**: Python 3.11, TypeScript/JavaScript, Next.js 14, FastAPI 0.115.0
**Primary Dependencies**: FastAPI, Better Auth (frontend), PyJWT, bcrypt, SQLModel, Next.js
**Storage**: Neon Serverless PostgreSQL
**Testing**: pytest
**Target Platform**: Web application (multi-user)
**Project Type**: Web application with frontend and backend separation
**Performance Goals**: <200ms API response time for authenticated requests
**Constraints**: JWT-based stateless authentication, 7-day token expiry, BETTER_AUTH_SECRET, user data isolation

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **✓ Functionality**: System will implement complete authentication with registration, login, and user data isolation
- **✓ Security**: Authentication will use JWT tokens as required by constitution
- **✓ Maintainability**: Code will follow modular patterns with standardized JWT handling
- **✓ Reproducibility**: API behavior will be standardized with JWT-based authentication
- **✓ Accuracy**: Data isolation will be preserved with proper JWT validation

### Gate Evaluation
- **✓ Gate: Security Standards**: JWT-based authentication will meet security requirements
- **✓ Gate: Authentication Standards**: Using JWT tokens with proper validation
- **✓ Gate: API Security Standards**: All protected endpoints will require JWT authentication

## Project Structure

### Documentation (this feature)

```text
specs/003-auth-security/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
backend/
├── src/
│   ├── models/
│   ├── services/
│   ├── api/
│   │   └── v1/
│   │       ├── endpoints/
│   │       └── deps.py
│   ├── middleware/
│   ├── utils/
│   └── database/
└── tests/

frontend/
├── src/
│   ├── app/
│   │   ├── lib/
│   │   ├── providers/
│   │   └── [page directories]
│   ├── components/
│   └── types/
└── tests/
```

**Structure Decision**: Web application with separated backend (FastAPI) and frontend (Next.js) with JWT-based authentication flow.

## Phase 0: Research & Discovery

### Research Findings

**Decision**: Use Better Auth for frontend with JWT-compatible backend
**Rationale**: Better Auth provides solid frontend authentication while a JWT-compatible backend maintains data isolation and follows security best practices
**Alternatives considered**: Pure custom JWT (too complex), pure Better Auth (challenging for FastAPI backend)

**Decision**: Implement JWT validation in FastAPI backend
**Rationale**: Practical approach that satisfies JWT requirement while working with Better Auth frontend
**Alternatives considered**: Session-based auth (doesn't meet stateless requirement)

**Decision**: Preserve data isolation functionality during migration
**Rationale**: Current implementation properly isolates user data, which is critical functionality that must continue working
**Alternatives considered**: Rewriting data isolation (rejected as current implementation is working correctly)

## Phase 1: Implementation Approach

### Backend Migration Strategy

**Step 1: JWT Configuration Update**
- Configure backend to use BETTER_AUTH_SECRET for JWT signing/verification
- Update JWT expiry to 7 days as required
- Maintain compatibility with Better Auth's JWT format

**Step 2: Backend Token Verification**
- Update backend middleware to validate JWT tokens (compatible with Better Auth format)
- Extract user ID from token claims for data isolation
- Reject invalid or expired tokens with 401 status

**Step 3: Update API Dependencies**
- Modify backend/api/v1/deps.py to use JWT verification
- Replace `get_current_user` and `get_authenticated_user` functions with JWT validation
- Ensure functions return compatible user object structure for data isolation

### Frontend Migration Strategy

**Step 4: Frontend Authentication Integration**
- Use Better Auth client for signup/signin UI
- Manage tokens according to Better Auth best practices
- Update ProtectedRoute component to use Better Auth provider
- Send JWT in Authorization header to backend API

### Critical Files to Modify

**Backend Files:**
- `backend/core/config.py` - Add JWT settings with BETTER_AUTH_SECRET
- `backend/middleware/auth.py` - Update JWT middleware validation
- `backend/api/v1/deps.py` - Update authentication dependencies to use JWT validation
- `backend/api/v1/endpoints/tasks.py` - Verify data isolation with new auth system
- `backend/utils/auth.py` - Update JWT utilities to use BETTER_AUTH_SECRET

**Frontend Files:**
- `frontend/src/app/lib/auth.ts` - Use Better Auth client functions
- `frontend/src/app/providers/ProtectedRoute.tsx` - Update to use Better Auth provider

## Phase 2: Detailed Implementation Plan

### Step 1: Better Auth Configuration (Frontend)
1. Configure Better Auth in Next.js frontend with JWT plugin
2. Set token expiry to 7 days as required
3. Implement BETTER_AUTH_SECRET for secure token signing
4. Enable email/password authentication

### Step 2: Backend JWT Configuration Update
1. Update JWT configuration to use BETTER_AUTH_SECRET from environment
2. Set JWT token expiry to 7 days to match spec requirement
3. Ensure JWT signing algorithm compatibility with Better Auth
4. Update secret management to use BETTER_AUTH_SECRET variable

### Step 3: Backend Authentication Update
1. Modify JWT validation middleware to work with Better Auth tokens
2. Read Authorization: Bearer <token> header in middleware
3. Verify token signature using BETTER_AUTH_SECRET
4. Decode token to extract user ID for data isolation
5. Reject invalid or expired tokens (return 401)

### Step 4: User Isolation Enforcement
1. Update all task endpoints to filter by authenticated user ID
2. Match token user ID with route parameters where needed
3. Block cross-user access attempts
4. Ensure all database queries are filtered by authenticated user

### Step 5: Frontend Integration
1. Implement signup and signin UI using Better Auth components
2. Configure Better Auth client to manage tokens appropriately
3. Update API calls to include Authorization header with JWT
4. Handle authentication state properly in React context

### Step 6: Testing & Validation
1. Test complete login/logout flow with Better Auth frontend
2. Verify JWT token validation and 7-day expiry on backend
3. Confirm data isolation between users remains intact
4. Ensure all API endpoints work correctly with new authentication
5. Validate that all functional requirements from spec are met

## Verification Steps

1. **User Registration Test**: Verify users can register using Better Auth UI
2. **User Login Test**: Verify users can log in and receive JWT tokens
3. **API Protection Test**: Verify that unauthorized requests return 401 status
4. **Data Isolation Test**: Verify users can only access their own tasks with JWT tokens
5. **Token Expiry Test**: Verify JWT tokens expire after 7 days as required
6. **End-to-End Test**: Complete user flow from registration to task management
7. **Cross-User Access Test**: Verify users cannot access other users' data
8. **Environment Configuration Test**: Verify BETTER_AUTH_SECRET is properly used

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| Frontend-Backend Auth Alignment | Practical implementation approach | Pure Better Auth backend not feasible for FastAPI |

This plan balances specification compliance with practical implementation considerations, using Better Auth for frontend and a JWT-compatible backend that meets all security requirements.