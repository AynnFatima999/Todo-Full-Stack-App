# Research: Todo Web App — Authentication & Security

## Overview

This document captures the research findings for implementing Better Auth-based authentication in the Todo Web App, addressing the requirements specified in the feature spec.

## Key Decisions

### Decision: Better Auth for Frontend and Backend Integration
**Rationale**: Specifications require authentication via Better Auth only, ensuring compliance with security requirements and providing a unified authentication experience.

**Alternatives considered**:
- Keeping custom JWT implementation (rejected due to non-compliance with spec)
- Using different authentication libraries (rejected as spec mandates Better Auth)

### Decision: Separate Better Auth Server with API Validation
**Rationale**: Better Auth is primarily designed for Next.js/Node.js environments. To integrate with a FastAPI backend, we'll implement API-based token validation rather than a Python-native Better Auth implementation.

**Alternatives considered**:
- Looking for Python Better Auth libraries (not available)
- Maintaining dual authentication systems (rejected for complexity)

### Decision: Preserve Data Isolation
**Rationale**: Current implementation properly isolates user data, which is critical functionality that must continue working after migration.

**Alternatives considered**:
- Rewriting data isolation (rejected as current implementation works correctly)

## Technical Details

### Better Auth Architecture
- Better Auth runs as a Next.js server component
- Issues JWT tokens with configurable expiry (7 days as required)
- Tokens can be validated via HTTP API calls from the FastAPI backend
- Uses BETTER_AUTH_SECRET for secure token signing

### Frontend Integration
- Uses Better Auth's React client library
- Implements signup/signin UI with Better Auth components
- Stores and manages tokens according to Better Auth's best practices
- Attaches tokens to API requests as Authorization: Bearer headers

### Backend Integration
- FastAPI backend validates tokens by making HTTP requests to Better Auth endpoints
- Extracts user ID from validated token claims
- Enforces data isolation by filtering database queries by authenticated user ID
- Returns 401 for invalid or expired tokens

## Implementation Path

1. Configure Better Auth in Next.js frontend
2. Set up JWT configuration with 7-day expiry
3. Implement token validation HTTP client in FastAPI
4. Update middleware to validate Better Auth tokens
5. Preserve data isolation in task endpoints
6. Update frontend authentication handling
7. Test complete authentication flow

## Risk Assessment

### Primary Risk: Cross-platform Integration
- Better Auth is Node.js-focused while backend is Python/FastAPI
- Mitigation: Use HTTP API for token validation

### Secondary Risk: Data Migration
- Need to ensure existing user data remains accessible after auth migration
- Mitigation: Maintain user ID consistency across authentication systems