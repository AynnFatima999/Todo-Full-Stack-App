---
id: 1
title: project-constitution
stage: constitution
date: 2026-02-05
surface: agent
model: claude-opus-4-5-20251101
feature: none
branch: master
user: acer
command: "/sp.constitution"
labels: ["constitution", "project-standards", "todo-app"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - ".specify/memory/constitution.md"
tests:
 - none
---

## Prompt

/sp.constitution

Project: Todo Full-Stack Web Application (Multi-User, JWT-Secured, Persistent)

Core principles:
- Functionality: All basic-level features fully implemented and working
- Security: User authentication and task isolation enforced via JWT
- Responsiveness: UI adapts seamlessly across devices and screen sizes
- Maintainability: Code structured for clarity, reuse, and future extension
- Reproducibility: API behavior consistent for all users, backed by tests
- Accuracy: Data correctly stored, retrieved, and filtered per user

Key standards:
- Frontend: Next.js 16+ (App Router), responsive pages, proper API integration
- Backend: FastAPI with SQLModel ORM, RESTful endpoints implemented
- Authentication: Better Auth issuing JWT, middleware verifying tokens
- Database: Neon Serverless PostgreSQL, persistent storage with user ownership
- API requests: All endpoints require JWT; unauthorized requests return 401
- Coding standards: Clean, modular, and documented code
- Testing: Basic unit and integration tests

## Response snapshot

Updated the project constitution file with comprehensive principles and standards for the Todo Full-Stack Web Application project, covering functionality, security, responsiveness, maintainability, reproducibility, and accuracy requirements.

## Outcome

- ✅ Impact: Created comprehensive project constitution with all required principles and standards
- 🧪 Tests: none
- 📁 Files: .specify/memory/constitution.md
- 🔁 Next prompts: none
- 🧠 Reflection: The new constitution provides clear guidelines for all project development activities.

## Evaluation notes (flywheel)

- Failure modes observed: PHR script not found at expected location, had to create file manually
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Verify PHR script location and availability