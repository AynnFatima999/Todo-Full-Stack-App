# Tasks: Todo Web App Backend & API

**Feature**: Todo Web App Backend & API
**Branch**: 002-backend-api
**Date**: 2026-02-05
**Generated from**: specs/002-backend-api/

## Overview

Implementation of a secure, user-isolated REST API for todo management with JWT authentication and Neon PostgreSQL persistence.

## Implementation Strategy

Build the backend API incrementally, starting with authentication foundation, then CRUD operations, and finally consistency features. Each user story should be independently testable and deliver business value.

**MVP Scope**: User Story 1 (Secured API Access) with basic JWT validation middleware

## Dependencies

- User Story 2 (CRUD Operations) requires User Story 1 (Secured API Access) foundation
- User Story 3 (Completion Management) requires User Story 1 and 2 foundations
- User Story 4 (API Consistency) spans across all other stories

## Parallel Execution Examples

Within each user story, these tasks can execute in parallel:
- API endpoint implementation
- Model validation
- Service layer methods
- Test creation

## Phase 1: Setup

- [X] T001 Create JWT utility functions in backend/utils/auth.py
- [X] T002 Set up JWT middleware in backend/middleware/auth.py
- [X] T003 Configure environment variables for JWT secrets in backend/core/config.py
- [X] T004 Set up database models with proper relationships in backend/models/task.py
- [X] T005 Initialize API router structure in backend/api/v1/api.py

## Phase 2: Foundational

- [X] T010 Implement JWT token validation utility in backend/utils/auth.py
- [X] T011 Create database session management in backend/db/session.py
- [X] T012 Implement user isolation helper in backend/api/v1/deps.py
- [X] T013 Set up response formatting utilities in backend/utils/response_formatter.py
- [X] T014 Configure error handling middleware in backend/middleware/error_handler.py

## Phase 3: [US1] Secured API Access

**Goal**: Implement JWT authentication validation on all API endpoints with user isolation

**Independent Test**: Can be fully tested by making API requests with and without valid JWT tokens, verifying that only authorized requests succeed and users only access their own data.

- [X] T020 [P] [US1] Create JWT authentication dependency in backend/api/v1/deps.py
- [X] T021 [P] [US1] Implement JWT validation middleware in backend/middleware/auth.py
- [X] T022 [P] [US1] Create user identity extractor from JWT in backend/utils/auth.py
- [ ] T023 [US1] Test unauthorized access returns 401 for all endpoints
- [ ] T024 [US1] Test valid JWT grants access to authenticated endpoints
- [ ] T025 [US1] Test JWT expiration handling
- [ ] T026 [US1] Test malformed JWT handling
- [ ] T027 [US1] Test consistent JWT validation across all endpoints

## Phase 4: [US2] CRUD Operations for Todos

**Goal**: Implement full CRUD operations for todo management with proper user isolation

**Independent Test**: Can be fully tested by performing all CRUD operations through the API and verifying they work correctly with proper authentication and user isolation.

- [X] T030 [P] [US2] Update Task model to enforce user_id field in backend/models/task.py
- [X] T031 [P] [US2] Create TaskCreate and TaskUpdate schemas in backend/schemas/task.py
- [X] T032 [P] [US2] Implement GET /api/v1/tasks endpoint in backend/api/v1/endpoints/tasks.py
- [X] T033 [P] [US2] Implement POST /api/v1/tasks endpoint in backend/api/v1/endpoints/tasks.py
- [X] T034 [P] [US2] Implement GET /api/v1/tasks/{id} endpoint in backend/api/v1/endpoints/tasks.py
- [X] T035 [P] [US2] Implement PUT /api/v1/tasks/{id} endpoint in backend/api/v1/endpoints/tasks.py
- [X] T036 [P] [US2] Implement DELETE /api/v1/tasks/{id} endpoint in backend/api/v1/endpoints/tasks.py
- [ ] T037 [US2] Test authenticated user can create todo
- [ ] T038 [US2] Test authenticated user can retrieve own todos only
- [ ] T039 [US2] Test authenticated user can update own todo
- [ ] T040 [US2] Test authenticated user can delete own todo
- [ ] T041 [US2] Test user cannot access other users' todos
- [ ] T042 [US2] Test proper error handling for CRUD operations

## Phase 5: [US3] Todo Completion Management

**Goal**: Implement completion status toggling with proper authentication and user isolation

**Independent Test**: Can be fully tested by toggling completion status through the API and verifying persistence and user isolation.

- [X] T045 [P] [US3] Implement PATCH /api/v1/tasks/{id}/completion endpoint in backend/api/v1/endpoints/tasks.py
- [ ] T046 [P] [US3] Add completion toggle service method in backend/services/task_service.py
- [ ] T047 [US3] Test authenticated user can toggle own todo completion
- [ ] T048 [US3] Test user cannot toggle others' todos completion status
- [ ] T049 [US3] Test completion status persists correctly
- [ ] T050 [US3] Test completion endpoint requires authentication

## Phase 6: [US4] Consistent API Responses

**Goal**: Ensure all API endpoints return consistent HTTP status codes and structured responses

**Independent Test**: Can be tested by making requests to all endpoints and verifying consistent status codes and response formats.

- [X] T055 [P] [US4] Create standardized response wrapper in backend/utils/response_formatter.py
- [ ] T056 [P] [US4] Implement common error responses in backend/schemas/errors.py
- [ ] T057 [US4] Update all endpoints to use consistent response format
- [ ] T058 [US4] Test successful operations return 2xx status codes
- [ ] T059 [US4] Test failed authentication returns 401 status codes
- [ ] T060 [US4] Test failed authorization returns 403 status codes
- [ ] T061 [US4] Test non-existent resources return 404 status codes
- [ ] T062 [US4] Test server errors return 500 status codes
- [ ] T063 [US4] Validate all responses follow JSON format standards

## Phase 7: Polish & Cross-Cutting

- [ ] T070 Add comprehensive logging to all endpoints in backend/utils/logger.py
- [ ] T071 Implement request rate limiting in backend/middleware/rate_limiter.py
- [ ] T072 Add input validation and sanitization to all endpoints
- [ ] T073 Create API documentation with examples in backend/docs/api.md
- [ ] T074 Conduct security audit of authentication implementation
- [ ] T075 Performance test API under load
- [ ] T076 Update README with API usage instructions
- [ ] T077 Run complete test suite for all implemented features