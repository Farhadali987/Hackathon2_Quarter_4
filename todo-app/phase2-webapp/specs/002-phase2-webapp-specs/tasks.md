---

description: "Task list for Todo App Phase II - Full-Stack Web Application"
---

# Tasks: Todo App Phase II - Full-Stack Web Application

**Input**: Design documents from `/specs/002-phase2-webapp-specs/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are included as they are important for authentication and data integrity.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Web app**: `backend/src/`, `frontend/src/`
- Paths shown below assume web app structure based on plan.md

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create monorepo structure with backend and frontend directories
- [ ] T002 Initialize Next.js project in frontend directory
- [ ] T003 Initialize backend project with necessary dependencies
- [ ] T004 [P] Configure linting and formatting tools for both frontend and backend
- [ ] T005 [P] Set up environment configuration management for both projects

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T006 Setup Neon Postgres database and connection pool
- [ ] T007 Configure Prisma ORM with database schema based on data-model.md
- [ ] T008 [P] Implement Better Auth framework for user authentication
- [ ] T009 [P] Setup API routing and middleware structure in Next.js
- [ ] T010 Create base User and Task models based on data-model.md
- [ ] T011 Configure error handling and logging infrastructure
- [ ] T012 Setup database migrations framework

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - New User Registration (Priority: P1) 🎯 MVP

**Goal**: Enable new users to create an account, verify their information, and begin using the todo app.

**Independent Test**: A new user can visit the registration page, submit valid credentials, receive confirmation, and access the application.

### Tests for User Story 1

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T013 [P] [US1] Contract test for POST /api/auth/register in backend/tests/contract/test_auth_register.py
- [ ] T014 [P] [US1] Integration test for user registration flow in backend/tests/integration/test_registration_flow.py
- [ ] T015 [P] [US1] Frontend component test for registration form in frontend/tests/components/test_registration_form.tsx

### Implementation for User Story 1

- [ ] T016 [P] [US1] Create User model in backend/prisma/schema.prisma (based on data-model.md)
- [ ] T017 [US1] Implement User service in backend/src/services/userService.ts
- [ ] T018 [US1] Implement POST /api/auth/register endpoint in backend/src/pages/api/auth/register.ts
- [ ] T019 [US1] Create registration page component in frontend/src/app/register/page.tsx
- [ ] T020 [US1] Add validation and error handling for registration
- [ ] T021 [US1] Add logging for user registration operations

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - User Authentication (Priority: P2)

**Goal**: Enable returning users to sign in securely to access their personal todo lists.

**Independent Test**: A returning user can visit the sign-in page, submit valid credentials, receive authentication token, and access their todo lists.

### Tests for User Story 2

- [ ] T022 [P] [US2] Contract test for POST /api/auth/login in backend/tests/contract/test_auth_login.py
- [ ] T023 [P] [US2] Contract test for POST /api/auth/logout in backend/tests/contract/test_auth_logout.py
- [ ] T024 [P] [US2] Contract test for GET /api/auth/me in backend/tests/contract/test_auth_me.py
- [ ] T025 [P] [US2] Integration test for user authentication flow in backend/tests/integration/test_auth_flow.py

### Implementation for User Story 2

- [ ] T026 [P] [US2] Implement POST /api/auth/login endpoint in backend/src/pages/api/auth/login.ts
- [ ] T027 [P] [US2] Implement POST /api/auth/logout endpoint in backend/src/pages/api/auth/logout.ts
- [ ] T028 [US2] Implement GET /api/auth/me endpoint in backend/src/pages/api/auth/me.ts
- [ ] T029 [US2] Create sign-in page component in frontend/src/app/login/page.tsx
- [ ] T030 [US2] Create sign-out functionality in frontend/src/components/auth/SignOutButton.tsx
- [ ] T031 [US2] Implement session management in frontend/src/lib/session.ts
- [ ] T032 [US2] Add validation and error handling for authentication
- [ ] T033 [US2] Integrate with User Story 1 components (if needed)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Todo Management (Priority: P3)

**Goal**: Enable users to create, read, update, delete, and mark todos as complete/incomplete.

**Independent Test**: A user can perform all CRUD operations on their todos and mark them as complete/incomplete.

### Tests for User Story 3

- [ ] T034 [P] [US3] Contract test for GET /api/todos in backend/tests/contract/test_todos_get.py
- [ ] T035 [P] [US3] Contract test for POST /api/todos in backend/tests/contract/test_todos_create.py
- [ ] T036 [P] [US3] Contract test for GET /api/todos/{id} in backend/tests/contract/test_todos_get_by_id.py
- [ ] T037 [P] [US3] Contract test for PUT /api/todos/{id} in backend/tests/contract/test_todos_update.py
- [ ] T038 [P] [US3] Contract test for PATCH /api/todos/{id}/toggle in backend/tests/contract/test_todos_toggle.py
- [ ] T039 [P] [US3] Contract test for DELETE /api/todos/{id} in backend/tests/contract/test_todos_delete.py
- [ ] T040 [P] [US3] Integration test for full todo management flow in backend/tests/integration/test_todo_flow.py

### Implementation for User Story 3

- [ ] T041 [P] [US3] Create Task model in backend/prisma/schema.prisma (based on data-model.md)
- [ ] T042 [US3] Implement Task service in backend/src/services/taskService.ts
- [ ] T043 [US3] Implement GET /api/todos endpoint in backend/src/pages/api/todos/index.ts
- [ ] T044 [US3] Implement POST /api/todos endpoint in backend/src/pages/api/todos/index.ts
- [ ] T045 [US3] Implement GET /api/todos/{id} endpoint in backend/src/pages/api/todos/[id].ts
- [ ] T046 [US3] Implement PUT /api/todos/{id} endpoint in backend/src/pages/api/todos/[id].ts
- [ ] T047 [US3] Implement PATCH /api/todos/{id}/toggle endpoint in backend/src/pages/api/todos/[id]/toggle.ts
- [ ] T048 [US3] Implement DELETE /api/todos/{id} endpoint in backend/src/pages/api/todos/[id].ts
- [ ] T049 [US3] Create TodoList component in frontend/src/components/todos/TodoList.tsx
- [ ] T050 [US3] Create TodoItem component in frontend/src/components/todos/TodoItem.tsx
- [ ] T051 [US3] Create TodoForm component in frontend/src/components/todos/TodoForm.tsx
- [ ] T052 [US3] Create dashboard page in frontend/src/app/dashboard/page.tsx
- [ ] T053 [US3] Add validation and error handling for todo operations
- [ ] T054 [US3] Integrate with User Story 1 and 2 components (authentication required)

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Session Management (Priority: P4)

**Goal**: Enable users to maintain their authenticated state across browser sessions with proper security.

**Independent Test**: A user can close their browser, reopen it later, and still be authenticated if their session is still valid.

### Tests for User Story 4

- [ ] T055 [P] [US4] Integration test for session persistence across browser restart in backend/tests/integration/test_session_persistence.py
- [ ] T056 [P] [US4] Security test for JWT token handling in backend/tests/security/test_jwt_security.py

### Implementation for User Story 4

- [ ] T057 [US4] Configure JWT token expiration and refresh in Better Auth
- [ ] T058 [US4] Implement token refresh mechanism in frontend/src/lib/tokenRefresh.ts
- [ ] T059 [US4] Add session persistence in frontend/src/lib/sessionPersistence.ts
- [ ] T060 [US4] Add proper token storage using HTTP-only cookies
- [ ] T061 [US4] Integrate with all previous user stories for seamless session management

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: User Story 5 - Multi-user Isolation (Priority: P5)

**Goal**: Ensure users can only access their own todos, with proper data isolation.

**Independent Test**: A user cannot access, modify, or delete another user's todos.

### Tests for User Story 5

- [ ] T062 [P] [US5] Security test for data isolation between users in backend/tests/security/test_data_isolation.py
- [ ] T063 [P] [US5] Integration test for user-specific todo access in backend/tests/integration/test_user_isolation.py

### Implementation for User Story 5

- [ ] T064 [US5] Add user ID validation in all todo endpoints to ensure proper ownership
- [ ] T065 [US5] Implement authorization middleware to check user ownership of resources
- [ ] T066 [US5] Update Task service to enforce user ownership checks
- [ ] T067 [US5] Add proper error handling for unauthorized access attempts
- [ ] T068 [US5] Integrate with all previous user stories to ensure continued functionality

**Checkpoint**: All user stories should now be independently functional with proper security

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T069 [P] Documentation updates in docs/
- [ ] T070 Code cleanup and refactoring
- [ ] T071 Performance optimization across all stories
- [ ] T072 [P] Additional unit tests in backend/tests/unit/ and frontend/tests/unit/
- [ ] T073 Security hardening based on security requirements from plan.md
- [ ] T074 UI/UX improvements based on accessibility requirements from plan.md
- [ ] T075 Final end-to-end testing across all user stories

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4 → P5)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - Integrates with US1/US2 but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - Integrates with US1-US4 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 3

```bash
# Launch all tests for User Story 3 together:
Task: "Contract test for GET /api/todos in backend/tests/contract/test_todos_get.py"
Task: "Contract test for POST /api/todos in backend/tests/contract/test_todos_create.py"
Task: "Contract test for GET /api/todos/{id} in backend/tests/contract/test_todos_get_by_id.py"
Task: "Contract test for PUT /api/todos/{id} in backend/tests/contract/test_todos_update.py"
Task: "Contract test for PATCH /api/todos/{id}/toggle in backend/tests/contract/test_todos_toggle.py"
Task: "Contract test for DELETE /api/todos/{id} in backend/tests/contract/test_todos_delete.py"
Task: "Integration test for full todo management flow in backend/tests/integration/test_todo_flow.py"

# Launch all models for User Story 3 together:
Task: "Create Task model in backend/prisma/schema.prisma"
Task: "Implement Task service in backend/src/services/taskService.ts"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence