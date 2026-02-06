---
id: 003
title: "Better Auth Frontend with JWT-Compatible Backend"
date: "2026-02-06"
status: "accepted"
authors:
  - "Claude Code Assistant"
tags:
  - "authentication"
  - "security"
  - "architecture"
---

# ADR 003: Better Auth Frontend with JWT-Compatible Backend

## Context

We need to implement secure authentication for the Todo web application that satisfies both frontend requirements (using Better Auth) and backend requirements (JWT-compliant authentication with data isolation). The original plan called for using Better Auth for frontend with a JWT-compatible backend that works with Better Auth tokens while maintaining data isolation.

## Decision

We chose to implement a hybrid approach where:
1. The frontend uses Better Auth client for authentication UI and token management
2. The backend is configured to accept and validate Better Auth-compatible JWT tokens
3. User data isolation is maintained by extracting user_id from JWT claims
4. Token expiry is set to 7 days as required by the specification
5. BETTER_AUTH_SECRET is used for token signing/verification compatibility

## Alternatives Considered

1. **Pure Custom JWT Implementation**: Would have required building complete auth UI components from scratch and managing complex token lifecycle. Rejected as it would require significantly more development effort.

2. **Pure Better Auth Backend**: Better Auth is primarily designed for Node.js/Next.js applications and would be difficult to integrate with our FastAPI backend. Rejected as it's not technically feasible.

3. **Traditional Session-Based Auth**: Doesn't meet the JWT/stateless requirement specified in the constitution. Rejected to comply with architectural constraints.

## Consequences

### Positive
- Leverages Better Auth's mature frontend authentication components
- Maintains full control over the backend authentication logic
- Preserves data isolation between users
- Complies with JWT requirements
- Allows for flexible customization of authentication behavior

### Negative
- Slight complexity in ensuring JWT compatibility between frontend and backend
- Need to carefully map Better Auth token claims to backend expectations
- Additional configuration required for secret management

## Implementation

- Frontend uses Better Auth client with custom configuration
- Backend validates JWT tokens using BETTER_AUTH_SECRET
- Token payload includes user_id for data isolation
- Expiration set to 7 days (10080 minutes)
- All API endpoints verify JWT tokens and filter by user_id