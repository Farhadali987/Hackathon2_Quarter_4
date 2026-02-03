# Tasks: AI-Powered Todo Chatbot

**Input**: Design documents from `/specs/002-ai-chatbot/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create MCP folder structure in mcp/
- [ ] T002 [P] Add required dependencies to backend/requirements.txt (FastAPI, OpenAI Agents SDK, Official MCP SDK, SQLModel, Neon Postgres, Better Auth)
- [ ] T003 [P] Create backend/src/models/ directory structure
- [ ] T004 [P] Create backend/src/services/ directory structure
- [ ] T005 [P] Create backend/src/mcp/ directory structure
- [ ] T006 [P] Create backend/src/agents/ directory structure
- [ ] T007 [P] Create backend/src/api/ directory structure
- [ ] T008 [P] Create frontend/src/components/ directory structure
- [ ] T009 [P] Create frontend/src/pages/ directory structure
- [ ] T010 [P] Create frontend/src/services/ directory structure

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T011 Setup database schema and migrations framework for Neon Postgres
- [ ] T012 [P] Implement authentication middleware using Better Auth JWT in backend/src/middleware/auth.py
- [ ] T013 [P] Create base models for Task, Conversation, and Message in backend/src/models/
- [ ] T014 [P] Create database migration scripts for Conversation and Message tables
- [ ] T015 Configure error handling and logging infrastructure in backend/src/utils/
- [ ] T016 Setup environment configuration management in backend/.env
- [ ] T017 Create MCP server foundation in mcp/mcp_server.py
- [ ] T018 [P] Create SQLModel definitions for Task, Conversation, and Message entities
- [ ] T019 Implement database connection pooling in backend/src/database.py

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Natural Language Task Management (Priority: P1) 🎯 MVP

**Goal**: Enable users to interact with their todo list using natural language to manage tasks more intuitively.

**Independent Test**: Can be fully tested by sending natural language commands like "Add buy milk" and verifying that a task is created, or "Show pending tasks" and verifying that tasks are listed.

### Implementation for User Story 1

- [ ] T020 [P] [US1] Create add_task MCP tool in mcp/tools/add_task.py
- [ ] T021 [P] [US1] Create list_tasks MCP tool in mcp/tools/list_tasks.py
- [ ] T022 [P] [US1] Create complete_task MCP tool in mcp/tools/complete_task.py
- [ ] T023 [P] [US1] Create delete_task MCP tool in mcp/tools/delete_task.py
- [ ] T024 [P] [US1] Create update_task MCP tool in mcp/tools/update_task.py
- [ ] T025 [US1] Implement OpenAI Agent setup with tool calling in backend/src/agents/chat_agent.py
- [ ] T026 [US1] Create conversation history fetch/save logic in backend/src/services/conversation_service.py
- [ ] T027 [US1] Implement FastAPI /api/{user_id}/chat route with JWT protection in backend/src/api/chat_routes.py
- [ ] T028 [US1] Add validation and error handling for natural language processing
- [ ] T029 [US1] Add logging for user story 1 operations

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Persistent Conversations (Priority: P2)

**Goal**: Ensure conversation context persists across sessions so users can continue where they left off.

**Independent Test**: Can be tested by starting a conversation, closing the application, restarting, and continuing the conversation with proper context.

### Implementation for User Story 2

- [ ] T030 [P] [US2] Enhance Conversation model with additional metadata fields
- [ ] T031 [US2] Update conversation history fetch logic to include metadata
- [ ] T032 [US2] Implement conversation context retrieval from database for each request
- [ ] T033 [US2] Add conversation persistence logic when saving responses
- [ ] T034 [US2] Update agent to maintain conversation context across requests
- [ ] T035 [US2] Add tests for conversation persistence after server restart

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Secure Access (Priority: P3)

**Goal**: Ensure chatbot interactions are secure and authenticated so task data remains private.

**Independent Test**: Can be tested by attempting to access the chat endpoint without a valid JWT token and verifying that access is denied.

### Implementation for User Story 3

- [ ] T036 [P] [US3] Enhance JWT validation to protect /api/{user_id}/chat endpoint
- [ ] T037 [US3] Implement user isolation to ensure proper user_id access control
- [ ] T038 [US3] Add security audit logging for authentication events
- [ ] T039 [US3] Implement proper error responses for authentication failures (401/403)
- [ ] T040 [US3] Add tests for authentication and authorization

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T041 [P] Update README with domain allowlist configuration steps for ChatKit
- [ ] T042 [P] Implement Urdu language support detection using langdetect library
- [ ] T043 [P] Create ChatKit UI integration in frontend/src/components/ChatInterface.jsx
- [ ] T044 [P] Add NEXT_PUBLIC_OPENAI_DOMAIN_KEY to frontend environment configuration
- [ ] T045 [P] Create API service for frontend to communicate with backend chat endpoint
- [ ] T046 [P] Documentation updates in docs/
- [ ] T047 Code cleanup and refactoring
- [ ] T048 Performance optimization across all stories
- [ ] T049 [P] Additional unit tests in backend/tests/unit/
- [ ] T050 Security hardening
- [ ] T051 Run quickstart.md validation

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
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all MCP tools for User Story 1 together:
Task: "Create add_task MCP tool in mcp/tools/add_task.py"
Task: "Create list_tasks MCP tool in mcp/tools/list_tasks.py"
Task: "Create complete_task MCP tool in mcp/tools/complete_task.py"
Task: "Create delete_task MCP tool in mcp/tools/delete_task.py"
Task: "Create update_task MCP tool in mcp/tools/update_task.py"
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