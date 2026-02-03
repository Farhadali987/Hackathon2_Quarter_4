---

description: "Task list for Todo App Phase II - Full-Stack Web Application"
---

# Tasks: Todo App Phase II - Full-Stack Web Application

**Input**: Design documents from `/specs/001-phase2-baseline/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are included as they are important for authentication and data integrity.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file path in descriptions

## Path Conventions

- **Web app**: `backend/src/`, `frontend/src/`
- Paths shown below assume web app structure based on plan.md

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 [P] Create monorepo structure with frontend and backend directories in project root
- [X] T002 [P] Initialize Next.js project in frontend directory with TypeScript and Tailwind CSS
- [X] T003 [P] Create .spec-kit/config.yaml with project configuration
- [X] T004 [P] Create CLAUDE.md and QWEN.md files with AI agent instructions
- [X] T005 [P] Update README.md with project overview and setup instructions

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T006 [P] Setup Neon Postgres database connection with DATABASE_URL environment variable
- [X] T007 [P] Configure Prisma ORM with database schema based on data-model.md
- [X] T008 [P] Implement Better Auth framework for user authentication in Next.js
- [X] T009 [P] Create SQLModel Task model with user_id foreign key in backend
- [X] T010 [P] Implement FastAPI JWT middleware with shared secret for authentication
- [X] T011 [P] Configure CORS settings for frontend-backend communication
- [X] T012 [P] Set up environment variables (BETTER_AUTH_SECRET, JWT_SECRET) management

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Authentication Implementation (Priority: P1) 🎯 MVP

**Goal**: Enable users to register and authenticate securely to access their personal todo lists.

**Independent Test**: A new user can register, sign in, and access the application with proper authentication.

### Implementation for User Story 1

- [X] T013 [P] [US1] Implement registration API route with email/password validation in backend/src/pages/api/auth/register.ts
- [X] T014 [P] [US1] Implement login API route with JWT token issuance in backend/src/pages/api/auth/login.ts
- [X] T015 [US1] Implement logout API route with token invalidation in backend/src/pages/api/auth/logout.ts
- [X] T016 [US1] Create frontend login page with form validation in frontend/src/app/login/page.tsx
- [X] T017 [US1] Create frontend signup page with form validation in frontend/src/app/signup/page.tsx
- [X] T018 [US1] Implement API client with JWT header management in frontend/src/lib/api-client.ts
- [X] T019 [US1] Add authentication context and hooks for session management in frontend/src/context/auth-context.tsx
- [X] T020 [US1] Implement protected route middleware for authenticated pages in frontend/src/middleware/auth-middleware.ts

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Task CRUD Operations (Priority: P2)

**Goal**: Enable users to create, read, update, delete, and toggle completion status of their tasks.

**Independent Test**: A user can perform all CRUD operations on their tasks with proper authentication.

### Implementation for User Story 2

- [X] T021 [P] [US2] Implement GET /api/tasks endpoint with user isolation in backend/src/pages/api/tasks/index.ts
- [X] T022 [P] [US2] Implement POST /api/tasks endpoint with user assignment in backend/src/pages/api/tasks/index.ts
- [X] T023 [US2] Implement GET /api/tasks/{id} endpoint with ownership check in backend/src/pages/api/tasks/[id].ts
- [X] T024 [US2] Implement PUT /api/tasks/{id} endpoint with ownership validation in backend/src/pages/api/tasks/[id].ts
- [X] T025 [US2] Implement PATCH /api/tasks/{id}/toggle endpoint with ownership validation in backend/src/pages/api/tasks/[id]/toggle.ts
- [X] T026 [US2] Implement DELETE /api/tasks/{id} endpoint with ownership validation in backend/src/pages/api/tasks/[id].ts
- [X] T027 [US2] Create responsive TaskList component with Tailwind CSS in frontend/src/components/TaskList.tsx
- [X] T028 [US2] Create responsive TaskForm component with Tailwind CSS in frontend/src/components/TaskForm.tsx
- [X] T029 [US2] Create TaskItem component with completion toggle in frontend/src/components/TaskItem.tsx
- [X] T030 [US2] Create dashboard page with task management in frontend/src/app/dashboard/page.tsx

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - UI/UX Implementation (Priority: P3)

**Goal**: Create a responsive, user-friendly interface for task management with proper authentication.

**Independent Test**: A user can navigate the application, perform all task operations, and have a good user experience.

### Implementation for User Story 3

- [X] T031 [P] [US3] Create responsive Navbar component with Tailwind CSS in frontend/src/components/Navbar.tsx
- [X] T032 [P] [US3] Implement responsive design for all pages using Tailwind CSS
- [ ] T033 [US3] Create user profile page with account management in frontend/src/app/profile/page.tsx
- [X] T034 [US3] Add loading and error states to all UI components
- [ ] T035 [US3] Implement task filtering and search functionality in frontend/src/components/TaskFilters.tsx
- [ ] T036 [US3] Add toast notifications for user feedback in frontend/src/components/Toast.tsx
- [ ] T037 [US3] Implement responsive sidebar navigation in frontend/src/components/Sidebar.tsx

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T038 [P] Update README.md with detailed API documentation
- [X] T039 [P] Add comprehensive error handling (401/403/404) across all API routes
- [X] T040 [P] Implement proper logging for authentication and task operations
- [X] T041 [P] Add input validation and sanitization to all API endpoints
- [X] T042 [P] Implement security headers and protections (XSS, CSRF, etc.)
- [ ] T043 [P] Add unit and integration tests for critical functionality
- [X] T044 [P] Perform security audit focusing on JWT handling and user isolation
- [X] T045 [P] Optimize database queries and add proper indexing

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Depends on US1 (auth)
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Depends on US1 and US2

### Within Each User Story

- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 2

```bash
# Launch all API endpoints for User Story 2 together:
Task: "Implement GET /api/tasks endpoint with user isolation in backend/src/pages/api/tasks/index.ts"
Task: "Implement POST /api/tasks endpoint with user assignment in backend/src/pages/api/tasks/index.ts"
Task: "Implement GET /api/tasks/{id} endpoint with ownership check in backend/src/pages/api/tasks/[id].ts"
Task: "Implement PUT /api/tasks/{id} endpoint with ownership validation in backend/src/pages/api/tasks/[id].ts"
Task: "Implement PATCH /api/tasks/{id}/toggle endpoint with ownership validation in backend/src/pages/api/tasks/[id]/toggle.ts"
Task: "Implement DELETE /api/tasks/{id} endpoint with ownership validation in backend/src/pages/api/tasks/[id].ts"

# Launch all UI components for User Story 2 together:
Task: "Create responsive TaskList component with Tailwind CSS in frontend/src/components/TaskList.tsx"
Task: "Create responsive TaskForm component with Tailwind CSS in frontend/src/components/TaskForm.tsx"
Task: "Create TaskItem component with completion toggle in frontend/src/components/TaskItem.tsx"
Task: "Create dashboard page with task management in frontend/src/app/dashboard/page.tsx"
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
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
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