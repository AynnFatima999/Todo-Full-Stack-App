# Implementation Tasks: Todo Web App — Authentication & Security

**Feature**: 003-auth-security | **Date**: 2026-02-06 | **Spec**: [specs/003-auth-security/spec.md](C:\Users\acer\Todo-Full-Stack-App\specs\003-auth-security\spec.md)

## Summary

Task breakdown for implementing secure authentication for the Todo web application using Better Auth for frontend and a JWT-compliant backend authentication system. Tasks are organized to ensure JWT tokens with 7-day expiry, user data isolation, and proper authentication on all API endpoints.

## Task Breakdown

### Task 1: Configure Better Auth in frontend
**Estimate**: 2 hours | **Priority**: High

#### Description
Configure Better Auth in Next.js frontend with JWT plugin, set token expiry to 7 days, implement BETTER_AUTH_SECRET for secure token signing, and enable email/password authentication.

#### Acceptance Criteria
- Better Auth client configured in frontend
- Token expiry set to 7 days (604800 seconds)
- BETTER_AUTH_SECRET properly configured
- Email/password authentication enabled
- Client properly integrated with existing UI

#### Subtasks
- [x] Install Better Auth dependencies if not already present
- [x] Create Better Auth client configuration
- [x] Set up JWT plugin with 7-day expiry
- [x] Integrate with existing login/signup UI
- [x] Test frontend authentication flow

#### Tests
```gherkin
Scenario: User registers with Better Auth
  Given the frontend has Better Auth configured
  When a user registers with email and password
  Then they should receive a valid JWT token
  And the token should have 7-day expiry

Scenario: User logs in with Better Auth
  Given the frontend has Better Auth configured
  When a user logs in with valid credentials
  Then they should receive a valid JWT token
  And the token should have 7-day expiry
```

#### Implementation Notes
- Ensure token management follows Better Auth best practices
- Verify compatibility with existing UI components

---

### Task 2: Update backend JWT configuration to use BETTER_AUTH_SECRET
**Estimate**: 1.5 hours | **Priority**: High

#### Description
Update JWT configuration in backend to use BETTER_AUTH_SECRET from environment, set JWT token expiry to 7 days to match spec requirement, ensure JWT signing algorithm compatibility with Better Auth, and update secret management to use BETTER_AUTH_SECRET variable.

#### Acceptance Criteria
- BETTER_AUTH_SECRET is used for JWT signing/verification
- JWT token expiry is set to 7 days (10080 minutes)
- Signing algorithm is HS256 (compatible with Better Auth)
- Fallback to SECRET_KEY if BETTER_AUTH_SECRET not set

#### Subtasks
- [x] Update backend/core/config.py to use BETTER_AUTH_SECRET
- [x] Set ACCESS_TOKEN_EXPIRE_MINUTES to 10080 (7 days)
- [x] Ensure backward compatibility with SECRET_KEY
- [x] Update environment variable documentation

#### Tests
```gherkin
Scenario: Backend generates JWT with BETTER_AUTH_SECRET
  Given BETTER_AUTH_SECRET is configured
  When backend generates a JWT token
  Then the token should be signed with BETTER_AUTH_SECRET
  And the token should have 7-day expiry

Scenario: Backend validates JWT with BETTER_AUTH_SECRET
  Given BETTER_AUTH_SECRET is configured
  When backend validates a JWT token
  Then the token should be verified using BETTER_AUTH_SECRET
```

#### Implementation Notes
- Maintain backward compatibility for smooth transition
- Document environment variable requirements

---

### Task 3: Modify JWT validation middleware to work with Better Auth tokens
**Estimate**: 2 hours | **Priority**: High

#### Description
Modify JWT validation middleware to work with Better Auth tokens, read Authorization: Bearer <token> header in middleware, verify token signature using BETTER_AUTH_SECRET, decode token to extract user ID for data isolation, and reject invalid or expired tokens (return 401).

#### Acceptance Criteria
- Middleware validates Better Auth-compatible JWT tokens
- Proper user ID extraction for data isolation
- Correct rejection of invalid/expired tokens
- Returns 401 for unauthorized requests

#### Subtasks
- [x] Update backend/middleware/auth.py to validate Better Auth tokens
- [x] Extract user ID from token claims for data isolation
- [x] Verify token signature using BETTER_AUTH_SECRET
- [x] Return proper 401 responses for invalid tokens
- [x] Test middleware with various token scenarios

#### Tests
```gherkin
Scenario: Valid Better Auth token is accepted
  Given a valid Better Auth JWT token
  When the middleware validates the token
  Then it should accept the token
  And extract the correct user information

Scenario: Invalid Better Auth token is rejected
  Given an invalid Better Auth JWT token
  When the middleware validates the token
  Then it should reject the token
  And return 401 Unauthorized status

Scenario: Expired Better Auth token is rejected
  Given an expired Better Auth JWT token
  When the middleware validates the token
  Then it should reject the token
  And return 401 Unauthorized status
```

#### Implementation Notes
- Ensure compatibility with Better Auth token structure
- Proper error handling for different token validation failures

---

### Task 4: Update frontend authentication integration
**Estimate**: 2.5 hours | **Priority**: High

#### Description
Implement signup and signin UI using Better Auth components, configure Better Auth client to manage tokens appropriately, update API calls to include Authorization header with JWT, and handle authentication state properly in React context.

#### Acceptance Criteria
- Signup and signin UI uses Better Auth components
- Tokens are properly managed by Better Auth client
- API calls include Authorization header with JWT
- Authentication state is handled in React context

#### Subtasks
- [x] Update login page to use Better Auth components
- [x] Update register page to use Better Auth components
- [x] Configure token management in React context
- [x] Update all API calls to include JWT in Authorization header
- [x] Implement logout functionality

#### Tests
```gherkin
Scenario: User signs up through Better Auth UI
  Given the Better Auth UI is configured
  When a user completes the signup form
  Then they should be registered successfully
  And receive an authentication token

Scenario: User signs in through Better Auth UI
  Given the Better Auth UI is configured
  When a user completes the signin form
  Then they should be authenticated successfully
  And receive an authentication token

Scenario: API calls include JWT token
  Given a user is authenticated
  When they make an API call
  Then the Authorization header should include the JWT token
```

#### Implementation Notes
- Ensure seamless integration with existing UI
- Handle token refresh scenarios appropriately

---

### Task 5: Test complete authentication flow
**Estimate**: 2 hours | **Priority**: High

#### Description
Test complete login/logout flow with Better Auth frontend, verify JWT token validation and 7-day expiry on backend, confirm data isolation between users remains intact, ensure all API endpoints work correctly with new authentication, and validate that all functional requirements from spec are met.

#### Acceptance Criteria
- Complete login/logout flow works with Better Auth
- JWT tokens have 7-day expiry as required
- Data isolation between users is preserved
- All API endpoints work with new authentication
- All functional requirements are satisfied

#### Subtasks
- [x] Test complete registration and login flow
- [x] Test logout functionality
- [x] Verify JWT token expiry is 7 days
- [x] Test data isolation between different users
- [x] Test all protected API endpoints
- [x] Perform end-to-end authentication flow test

#### Tests
```gherkin
Scenario: Complete authentication flow works
  Given Better Auth is configured on frontend
  And JWT validation is configured on backend
  When a user registers, logs in, performs actions, and logs out
  Then all steps should complete successfully
  And data isolation should be maintained

Scenario: Different users have isolated data
  Given two different users are authenticated
  When they access their respective data
  Then they should only see their own data
  And not have access to each other's data

Scenario: API endpoints require valid JWT
  Given authentication is required for protected endpoints
  When an unauthenticated request is made to a protected endpoint
  Then it should return 401 Unauthorized
```

#### Implementation Notes
- Perform comprehensive testing of all authentication scenarios
- Verify security measures are effective