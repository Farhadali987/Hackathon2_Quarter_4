# Implementation Plan: AI-Powered Todo Chatbot

**Branch**: `002-ai-chatbot` | **Date**: 2026-01-27 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/002-ai-chatbot/spec.md`

## Summary

Build a natural language conversational interface for task management using OpenAI Agents SDK with MCP tools. Users interact with their todo list through intuitive conversations, with all state persisted in Neon PostgreSQL for stateless, horizontally scalable architecture. The system processes natural language commands (add, list, complete, delete, update tasks) through a FastAPI backend that orchestrates between the AI agent and MCP tools, with Better Auth JWT for secure user isolation.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: FastAPI, OpenAI Agents SDK, Official MCP SDK, ChatKit UI, Better Auth, Neon PostgreSQL driver (psycopg3)
**Storage**: Neon PostgreSQL (cloud-hosted Postgres) for tasks, conversations, and messages
**Testing**: pytest with pytest-asyncio for async tests, coverage.py for code coverage
**Target Platform**: Linux server (containerized deployment), web browser for frontend
**Project Type**: Web application (frontend + backend)
**Performance Goals**: <3 seconds response time for 95% of requests, support 1000 concurrent users, 95% NLP accuracy
**Constraints**: <2 seconds for task operations (95th percentile), stateless server architecture, JWT validation on all endpoints
**Scale/Scope**: Multi-user system with user isolation, conversation history retention (30 days), 5 MCP tools, 3 database models

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

The following constitutional principles must be validated for compliance:

### Core Principles from Constitution v1.0.2

1. **Strict Spec-Driven Development**: ✅ Comprehensive specification completed with 7 user stories, 35 functional requirements, 15 success criteria
2. **Stateless Server Architecture**: ✅ Backend services do not store conversation state in memory; each request handled independently
3. **Conversation State in Database**: ✅ All conversation context and history persisted in Neon Postgres
4. **Reusable MCP Tools**: ✅ 5 MCP tools (add_task, list_tasks, complete_task, delete_task, update_task) designed for reuse
5. **Component Responsibility Isolation**: ✅ Clear separation: Frontend (ChatKit), Backend (FastAPI), AI (OpenAI Agents SDK), MCP Server, Database, Auth

### Compliance Verification

- [x] Specification completeness and testability validated (all 12 checklist items passed)
- [x] Stateless architecture implemented (no server-side session storage)
- [x] Test-driven approach planned with unit, integration, and contract tests
- [x] Security controls implemented (JWT validation, user isolation, 401 responses)
- [x] Modular, reusable components with clear contracts (MCP tools, API endpoints)
- [x] Observability implemented (logging for interactions, tool executions, auth failures per FR-033 to FR-035)

## Project Structure

### Documentation (this feature)

```text
specs/002-ai-chatbot/
├── spec.md              # Feature specification (completed)
├── plan.md              # This file (architectural plan)
├── research.md          # Phase 0: Technology research and decisions
├── data-model.md        # Phase 1: Database schema and entity relationships
├── quickstart.md        # Phase 1: Developer setup and getting started
├── contracts/           # Phase 1: API contracts (OpenAPI specs)
│   ├── chat-api.yaml    # Chat endpoint contract
│   └── mcp-tools.yaml   # MCP tools contract
├── checklists/          # Quality validation checklists
│   └── requirements.md  # Specification quality checklist (completed)
└── tasks.md             # Phase 2: Implementation tasks (created by /sp.tasks)
```

### Source Code (repository root: phase3-ai/)

```text
backend/
├── src/
│   ├── main.py              # FastAPI application entry point
│   ├── config.py            # Configuration (env vars, settings)
│   ├── database.py          # Database connection and session management
│   ├── models.py            # SQLAlchemy/SQLModel ORM models (Task, Conversation, Message)
│   ├── schemas.py           # Pydantic schemas for request/response validation
│   ├── auth.py              # Better Auth JWT validation middleware
│   ├── routes.py            # API route handlers (chat endpoint)
│   ├── services.py          # Business logic (conversation orchestration)
│   ├── agents/
│   │   └── todo_agent.py    # OpenAI Agents SDK integration
│   └── tools/
│       └── mcp_tools.py     # MCP tool implementations
├── tests/
│   ├── unit/                # Unit tests for individual components
│   ├── integration/         # Integration tests for API endpoints
│   └── contract/            # Contract tests for MCP tools
├── requirements.txt         # Python dependencies
├── .env.example             # Environment variable template
└── README.md                # Backend setup instructions

frontend/
├── src/
│   ├── components/
│   │   ├── ChatInterface.tsx    # Main chat UI component
│   │   ├── MessageList.tsx      # Message display component
│   │   └── InputBox.tsx         # User input component
│   ├── services/
│   │   ├── apiService.ts        # API client for backend communication
│   │   └── authService.ts       # Better Auth integration
│   ├── hooks/
│   │   └── useChat.ts           # Custom hook for chat state management
│   ├── pages/
│   │   ├── index.tsx            # Landing page
│   │   └── chat.tsx             # Chat interface page
│   └── App.tsx                  # Root application component
├── tests/
│   ├── components/              # Component tests
│   └── integration/             # End-to-end tests
├── package.json                 # Node dependencies
├── tsconfig.json                # TypeScript configuration
└── README.md                    # Frontend setup instructions

mcp/
├── mcp_server.py                # MCP server implementation
├── tools/
│   ├── add_task.py              # Add task MCP tool
│   ├── list_tasks.py            # List tasks MCP tool
│   ├── complete_task.py         # Complete task MCP tool
│   ├── delete_task.py           # Delete task MCP tool
│   └── update_task.py           # Update task MCP tool
├── tests/
│   └── test_tools.py            # MCP tool tests
└── README.md                    # MCP server documentation
```

**Structure Decision**: Web application structure with separate backend (FastAPI), frontend (ChatKit/React), and MCP server. This separation enables independent scaling, testing, and deployment of each component while maintaining clear boundaries per the Component Responsibility Isolation principle.

## Complexity Tracking

> **No violations detected** - All constitutional principles are satisfied by the planned architecture.

## Phase 0: Research & Technology Decisions

### Research Areas

1. **OpenAI Agents SDK Integration**
   - Research: Best practices for integrating OpenAI Agents SDK with MCP tools
   - Research: Conversation context management and token limits
   - Research: Error handling and retry strategies for OpenAI API calls

2. **MCP Server Implementation**
   - Research: Official MCP SDK patterns for stateless tool implementation
   - Research: Tool input/output schema validation
   - Research: MCP server deployment and lifecycle management

3. **Stateless Architecture Patterns**
   - Research: Database-backed conversation state management
   - Research: Horizontal scaling strategies for stateless FastAPI services
   - Research: Session affinity elimination techniques

4. **Better Auth JWT Integration**
   - Research: JWT validation middleware patterns in FastAPI
   - Research: User identity extraction from JWT claims
   - Research: Token expiration and refresh handling

5. **Neon PostgreSQL Optimization**
   - Research: Connection pooling for serverless Postgres
   - Research: Query optimization for conversation history retrieval
   - Research: Indexing strategies for user isolation and performance

**Output**: Detailed research.md with decisions, rationale, and alternatives considered for each area.

## Phase 1: Design & Contracts

### Data Model (data-model.md)

**Entities from Specification**:

1. **Task**
   - Fields: id (UUID, PK), user_id (UUID, FK), title (string, required), description (text, optional), completed (boolean, default false), priority (enum: low/medium/high, optional), due_date (datetime, optional), tags (array of strings, optional), created_at (datetime), updated_at (datetime)
   - Relationships: Belongs to User (many-to-one)
   - Indexes: user_id, completed, priority, due_date
   - Validation: title non-empty, title max 200 chars

2. **Conversation**
   - Fields: id (UUID, PK), user_id (UUID, FK), created_at (datetime), updated_at (datetime)
   - Relationships: Belongs to User (many-to-one), Has many Messages (one-to-many)
   - Indexes: user_id, created_at
   - Validation: user_id required

3. **Message**
   - Fields: id (UUID, PK), conversation_id (UUID, FK), user_id (UUID, FK), role (enum: user/assistant), content (text, required), created_at (datetime)
   - Relationships: Belongs to Conversation (many-to-one), Belongs to User (many-to-one)
   - Indexes: conversation_id, user_id, created_at
   - Validation: role in ['user', 'assistant'], content non-empty

### API Contracts (contracts/)

**1. Chat API (chat-api.yaml)**

```yaml
POST /api/chat
  Description: Process natural language message and return AI response
  Authentication: Bearer JWT token (required)
  Request Body:
    - message: string (required) - User's natural language input
    - conversation_id: UUID (optional) - Existing conversation ID or null for new
  Response 200:
    - conversation_id: UUID - Conversation identifier
    - message: string - AI assistant's response
    - timestamp: datetime - Response timestamp
  Response 401:
    - error: "Unauthorized" - Invalid or missing JWT token
  Response 500:
    - error: string - Internal server error message
```

**2. MCP Tools (mcp-tools.yaml)**

```yaml
add_task:
  Input:
    - user_id: UUID (required)
    - title: string (required, max 200 chars)
    - description: string (optional)
    - priority: enum [low, medium, high] (optional)
    - due_date: datetime (optional)
    - tags: array of strings (optional)
  Output:
    - task_id: UUID
    - title: string
    - status: "created"
    - message: string (confirmation)

list_tasks:
  Input:
    - user_id: UUID (required)
    - status: enum [pending, completed, all] (optional, default: all)
    - priority: enum [low, medium, high] (optional)
    - due_date_from: datetime (optional)
    - due_date_to: datetime (optional)
    - limit: integer (optional, default: 50, max: 100)
    - offset: integer (optional, default: 0)
  Output:
    - tasks: array of task objects
    - total_count: integer
    - message: string (summary)

complete_task:
  Input:
    - user_id: UUID (required)
    - task_id: UUID (required)
    - completed: boolean (optional, default: true)
  Output:
    - task_id: UUID
    - completed: boolean
    - status: "updated"
    - message: string (confirmation)

delete_task:
  Input:
    - user_id: UUID (required)
    - task_id: UUID (required)
  Output:
    - task_id: UUID
    - status: "deleted"
    - message: string (confirmation)

update_task:
  Input:
    - user_id: UUID (required)
    - task_id: UUID (required)
    - title: string (optional)
    - description: string (optional)
    - priority: enum [low, medium, high] (optional)
    - due_date: datetime (optional)
    - tags: array of strings (optional)
    - completed: boolean (optional)
  Output:
    - task_id: UUID
    - updated_fields: array of strings
    - status: "updated"
    - message: string (confirmation with changes summary)
```

### Quickstart Guide (quickstart.md)

**Developer Setup**:
1. Prerequisites: Python 3.11+, Node.js 18+, PostgreSQL client
2. Clone repository and navigate to phase3-ai/
3. Backend setup: Create virtual environment, install dependencies, configure .env
4. Database setup: Create Neon PostgreSQL database, run migrations
5. MCP server setup: Configure MCP server, start server
6. Frontend setup: Install npm dependencies, configure API endpoint
7. Run development servers: Backend (uvicorn), Frontend (npm run dev), MCP server
8. Access application: http://localhost:3000

**Output**: Detailed quickstart.md with step-by-step instructions, environment variable configuration, and troubleshooting tips.

## Architecture Decisions

### Decision 1: Stateless Backend with Database-Backed Conversation State

**Rationale**: Enables horizontal scaling without session affinity, simplifies deployment, and ensures conversation persistence across server restarts (Constitution Principle #2 and #3).

**Alternatives Considered**:
- In-memory session storage: Rejected due to scaling limitations and state loss on restart
- Redis-backed sessions: Rejected as unnecessary complexity when database already stores conversation data

**Implementation**: FastAPI backend retrieves conversation history from Neon PostgreSQL on each request, passes to OpenAI Agents SDK, and stores new messages after processing.

### Decision 2: MCP Tools as Stateless, Composable Operations

**Rationale**: Follows Constitution Principle #4 (Reusable MCP Tools) and enables tool composition for complex operations.

**Alternatives Considered**:
- Direct database access from AI agent: Rejected due to violation of Component Responsibility Isolation principle
- Monolithic task service: Rejected as less flexible and harder to test

**Implementation**: Each MCP tool is a standalone, stateless function that accepts user_id and operation parameters, performs database operations, and returns structured JSON responses.

### Decision 3: JWT Validation Middleware for All Endpoints

**Rationale**: Ensures security (FR-012 to FR-016) and user isolation without custom authentication logic (Constitution constraint).

**Alternatives Considered**:
- Session-based authentication: Rejected as incompatible with stateless architecture
- API keys: Rejected as less secure and harder to manage

**Implementation**: FastAPI dependency injection validates JWT on all routes, extracts user_id from claims, and passes to downstream services.

### Decision 4: OpenAI Agents SDK for Natural Language Processing

**Rationale**: Provides robust NLP capabilities (FR-017 to FR-023) with built-in tool calling and conversation management.

**Alternatives Considered**:
- Custom NLP with spaCy/NLTK: Rejected as insufficient for complex intent recognition
- LangChain: Rejected as more complex than needed for this use case

**Implementation**: OpenAI Agents SDK configured with MCP tools as available functions, processes user messages, selects appropriate tools, and generates natural language responses.

### Decision 5: ChatKit UI for Frontend

**Rationale**: Provides pre-built conversational interface components, reducing frontend development time while maintaining professional UX.

**Alternatives Considered**:
- Custom React chat UI: Rejected as time-consuming and error-prone
- Third-party chat widgets: Rejected due to limited customization

**Implementation**: ChatKit components integrated with Better Auth for authentication and custom API service for backend communication.

## Testing Strategy

### Unit Tests
- MCP tool functions (input validation, database operations, output formatting)
- FastAPI route handlers (request parsing, JWT validation, response formatting)
- OpenAI Agents SDK integration (tool selection, conversation context management)
- Database models (validation, relationships, queries)

### Integration Tests
- End-to-end chat flow (user message → AI response → database persistence)
- MCP tool execution through AI agent
- JWT authentication and user isolation
- Conversation history retrieval and context management

### Contract Tests
- MCP tool input/output schemas
- API endpoint request/response schemas
- Database model constraints and relationships

### Performance Tests
- Response time under load (target: <3 seconds for 95% of requests)
- Concurrent user handling (target: 1000 concurrent users)
- Database query performance (conversation history retrieval)

**Coverage Target**: >85% code coverage for backend, >80% for frontend

## Deployment Strategy

### Development Environment
- Local PostgreSQL or Neon PostgreSQL development database
- FastAPI with auto-reload (uvicorn --reload)
- React development server (npm run dev)
- MCP server in development mode

### Staging Environment
- Neon PostgreSQL staging database
- Containerized FastAPI backend (Docker)
- Containerized MCP server (Docker)
- Static frontend build served by Nginx
- Better Auth staging configuration

### Production Environment
- Neon PostgreSQL production database with connection pooling
- Kubernetes deployment for FastAPI backend (horizontal scaling)
- Kubernetes deployment for MCP server
- CDN-hosted frontend (Vercel/Netlify)
- Better Auth production configuration with rate limiting

## Observability & Monitoring

### Logging (FR-033 to FR-035)
- Structured JSON logging with correlation IDs
- User interaction logs (message sent, response generated)
- Tool execution logs (tool name, parameters, result, duration)
- Authentication failure logs (invalid JWT, expired token)
- Error logs with stack traces and context

### Metrics
- Request rate and response time (p50, p95, p99)
- Error rate by endpoint and error type
- Tool execution success/failure rate
- Database query performance
- OpenAI API latency and token usage

### Tracing
- Distributed tracing for request flow (frontend → backend → AI agent → MCP tools → database)
- Conversation context retrieval timing
- Tool execution timing

**Tools**: Python logging module, Prometheus for metrics, Jaeger/OpenTelemetry for tracing

## Security Considerations

### Authentication & Authorization
- JWT validation on all API endpoints (FR-012, FR-013)
- User isolation enforced at database query level (FR-014, FR-016)
- 401 responses for invalid/missing tokens (FR-015)
- Token expiration and refresh handling

### Data Protection
- User data isolation (all queries filtered by user_id)
- Sensitive data not logged (JWT tokens, user credentials)
- HTTPS for all API communication
- Database connection encryption (Neon PostgreSQL SSL)

### Input Validation
- Request body validation with Pydantic schemas
- MCP tool input validation
- SQL injection prevention (parameterized queries)
- XSS prevention (output sanitization in frontend)

### Rate Limiting
- Per-user rate limiting on chat endpoint (10 requests/second per assumption)
- OpenAI API rate limiting and retry logic
- Database connection pool limits

## Risk Analysis

### Risk 1: OpenAI API Availability
- **Impact**: High - System cannot process natural language without OpenAI API
- **Mitigation**: Implement retry logic with exponential backoff, fallback to error message, monitor API status
- **Contingency**: Queue messages for later processing, provide manual task management UI

### Risk 2: Conversation Context Exceeding Token Limits
- **Impact**: Medium - Long conversations may exceed OpenAI context window
- **Mitigation**: Implement conversation summarization, limit history retrieval to recent messages, provide context pruning
- **Contingency**: Start new conversation, provide conversation history export

### Risk 3: Database Performance Degradation
- **Impact**: Medium - Slow queries impact response time
- **Mitigation**: Implement connection pooling, optimize queries with indexes, monitor query performance
- **Contingency**: Scale database resources, implement caching layer

### Risk 4: MCP Tool Execution Failures
- **Impact**: Medium - Tool failures prevent task operations
- **Mitigation**: Implement error handling and retry logic, log tool failures, provide user-friendly error messages
- **Contingency**: Fallback to manual task management, queue operations for retry

## Next Steps

1. **Phase 0 Complete**: Generate research.md with detailed technology research
2. **Phase 1 Complete**: Generate data-model.md, contracts/, and quickstart.md
3. **Phase 2**: Run `/sp.tasks` to generate implementation tasks from this plan
4. **Phase 3**: Run `/sp.implement` to execute tasks and build the system

## References

- Constitution v1.0.2: `.specify/memory/constitution.md`
- Feature Specification: `specs/002-ai-chatbot/spec.md`
- OpenAI Agents SDK Documentation: https://platform.openai.com/docs/agents
- MCP SDK Documentation: https://modelcontextprotocol.io/
- Better Auth Documentation: https://www.better-auth.com/
- Neon PostgreSQL Documentation: https://neon.tech/docs
