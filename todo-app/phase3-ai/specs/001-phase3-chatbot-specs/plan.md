# Implementation Plan: Phase III - Chatbot Interface for Todo App

**Branch**: `001-phase3-chatbot-specs` | **Date**: 1 January 2026 | **Spec**: [link]
**Input**: Feature specification from `/specs/[###-feature-name]/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implement a conversational interface for the todo application using natural language processing. The system will integrate ChatKit for the frontend, FastAPI for the backend, OpenAI Agents for natural language understanding, and MCP server for tool execution. The architecture follows a stateless approach to ensure scalability and reliability.

## Monorepo Structure

### Updated folder tree (including new MCP server code)

```text
backend/
├── src/
│   ├── models/
│   │   ├── task.py
│   │   ├── conversation.py
│   │   └── message.py
│   ├── services/
│   │   ├── auth.py
│   │   ├── task_service.py
│   │   ├── conversation_service.py
│   │   └── nlp_service.py
│   ├── api/
│   │   ├── auth.py
│   │   ├── chat.py
│   │   └── tasks.py
│   └── tools/
│       ├── add_task.py
│       ├── list_tasks.py
│       ├── complete_task.py
│       ├── delete_task.py
│       └── update_task.py
└── tests/

frontend/
├── src/
│   ├── components/
│   │   ├── ChatBubble.tsx
│   │   ├── InputForm.tsx
│   │   ├── LoadingSpinner.tsx
│   │   └── TaskPreview.tsx
│   ├── pages/
│   │   └── chat.tsx
│   └── services/
│       └── api.ts
└── tests/

mcp/
└── mcp_server.py

nlp/
└── ai_assistant.py

specs/
└── 001-phase3-chatbot-specs/
    ├── spec.md
    ├── plan.md
    ├── research.md
    ├── data-model.md
    ├── quickstart.md
    └── contracts/
        └── openapi.yaml
```

## Dependencies

### All packages (ChatKit, OpenAI Agents SDK, MCP SDK, FastAPI, SQLModel, Better Auth)

- **Frontend**:
  - `@chatscope/chat-ui-kit-react`: ChatKit UI components
  - `react`: Frontend framework
  - `next`: React framework for production
  - `axios`: HTTP client for API requests

- **Backend**:
  - `fastapi`: Web framework for API
  - `uvicorn`: ASGI server
  - `sqlmodel`: SQL database library
  - `pydantic`: Data validation
  - `python-multipart`: Form data parsing
  - `better-auth`: Authentication library (from Phase II)
  - `openai`: OpenAI API client
  - `python-jose`: JWT token handling
  - `passlib`: Password hashing
  - `mcp-sdk`: Model Context Protocol SDK

- **Development**:
  - `pytest`: Testing framework
  - `pytest-asyncio`: Async testing support
  - `mypy`: Static type checking
  - `black`: Code formatting
  - `isort`: Import sorting

## Authentication Flow

### JWT validation for chat endpoint, reuse Phase II Better Auth setup

1. **User Login**: User authenticates through Better Auth (from Phase II)
2. **JWT Generation**: Better Auth generates JWT token with user_id and permissions
3. **Token Storage**: Token is stored in frontend (localStorage/cookie)
4. **API Requests**: Token is included in Authorization header for all requests
5. **JWT Validation**: Chat endpoint validates JWT token on each request
6. **User Context**: Token payload provides user_id for data isolation

```python
# Example JWT validation in FastAPI
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt

security = HTTPBearer()

def validate_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("user_id")
        if user_id is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
        return user_id
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
```

## Database Setup

### Migration plan for new conversation and message tables

1. **Create Models**: Define SQLModel classes for Conversation and Message
2. **Generate Migration**: Use Alembic to generate migration script
3. **Update Existing Models**: Add foreign key relationships to existing Task model
4. **Apply Migration**: Run migration in development, staging, and production
5. **Verify Data**: Confirm tables created with proper constraints and indexes

```python
# Example SQLModel definitions
from sqlmodel import SQLModel, Field, Relationship
from typing import Optional
import uuid

class Conversation(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    user_id: uuid.UUID = Field(foreign_key="user.id")
    title: Optional[str] = Field(default=None)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class Message(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    conversation_id: uuid.UUID = Field(foreign_key="conversation.id")
    sender_type: str = Field(regex="^(user|bot)$")
    content: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    action_performed: Optional[str] = Field(default=None)
    task_details: Optional[dict] = Field(default=None, sa_column=Column(JSON))
```

## MCP Tools Setup

### Stateless tool definitions and integration with FastAPI

1. **Define Tools**: Create stateless Python functions for each task operation
2. **Register Tools**: Register tools with MCP server
3. **Tool Interface**: Define standard interface for all tools
4. **Integration**: Connect tools to FastAPI endpoints
5. **Validation**: Add input validation to all tools

```python
# Example MCP tool definition
from mcp import server, types
from typing import Dict, Any

async def add_task_tool(params: Dict[str, Any]) -> Dict[str, Any]:
    """Add a new task to the user's todo list."""
    title = params.get("title")
    description = params.get("description", "")
    due_date = params.get("due_date")
    priority = params.get("priority", "medium")
    
    # Validate inputs
    if not title:
        raise ValueError("Title is required")
    
    # Create task in database
    task = await create_task(title, description, due_date, priority)
    
    return {
        "task_id": str(task.id),
        "title": task.title,
        "status": task.status
    }

# Register the tool with MCP server
mcp_server = server.Server("todo-tools")
mcp_server.add_tool("add_task", add_task_tool)
```

## Chat Flow

### Step-by-step request cycle (receive message, fetch history, run agent, store response)

1. **Receive Message**: Chat endpoint receives user message with JWT token
2. **Validate Token**: Verify JWT token and extract user_id
3. **Fetch History**: Retrieve conversation history from database
4. **Prepare Context**: Format conversation history for AI agent
5. **Run Agent**: Execute OpenAI agent with user message and context
6. **Process Tools**: Execute MCP tools as requested by agent
7. **Generate Response**: Create natural language response
8. **Store Interaction**: Save user message and bot response to database
9. **Return Response**: Send response back to frontend

```python
@router.post("/chat")
async def process_chat_message(
    user_id: str = Depends(validate_token),
    chat_request: ChatRequest = Body(...)
):
    # 1. Fetch conversation history
    conversation = await get_or_create_conversation(user_id, chat_request.conversation_id)
    
    # 2. Prepare context for AI agent
    conversation_history = await get_conversation_messages(conversation.id)
    
    # 3. Run AI agent with context
    agent_response = await ai_agent.process_message(
        user_message=chat_request.message,
        conversation_history=conversation_history
    )
    
    # 4. Store user message
    await store_message(
        conversation_id=conversation.id,
        sender_type="user",
        content=chat_request.message
    )
    
    # 5. Store bot response
    bot_message = await store_message(
        conversation_id=conversation.id,
        sender_type="bot",
        content=agent_response.response_text,
        action_performed=agent_response.action_performed,
        task_details=agent_response.task_details
    )
    
    # 6. Return response
    return ChatResponse(
        conversation_id=conversation.id,
        response=agent_response.response_text,
        action_performed=agent_response.action_performed,
        task_details=agent_response.task_details,
        timestamp=bot_message.timestamp
    )
```

## Implementation Order

### Logical sequence (e.g., DB models, MCP tools, agent logic, ChatKit UI)

1. **Database Models**: Create SQLModel definitions for Conversation and Message
2. **Database Migrations**: Generate and apply database schema changes
3. **MCP Tools**: Implement stateless tools for task operations
4. **MCP Server**: Set up MCP server to handle tool requests
5. **Backend Services**: Create services for authentication, task management, and conversation handling
6. **API Endpoints**: Implement FastAPI endpoints for chat functionality
7. **AI Integration**: Connect OpenAI agent to process natural language
8. **Frontend Components**: Create ChatKit UI components
9. **Frontend Pages**: Implement chat page with real-time communication
10. **Integration Testing**: Test complete flow from UI to database

## Cross-cutting Concerns

### CORS, env vars, OpenAI domain allowlist for ChatKit

- **CORS Configuration**: Allow requests from frontend domain
- **Environment Variables**:
  - `OPENAI_API_KEY`: API key for OpenAI
  - `DATABASE_URL`: Database connection string
  - `JWT_SECRET_KEY`: Secret for JWT token signing
  - `MCP_SERVER_URL`: URL for MCP server
- **Security**: Implement rate limiting and input validation
- **OpenAI Domain Allowlist**: Configure ChatKit to allow OpenAI domain for API requests
- **Logging**: Implement structured logging for debugging
- **Monitoring**: Add metrics collection for performance tracking

## Testing Strategy

### Manual tests for chatbot commands and conversation persistence

- **Unit Tests**: Test individual components (models, services, tools)
- **Integration Tests**: Test API endpoints and database interactions
- **Manual Tests**:
  - Add task via natural language: "Add a task to buy groceries"
  - List tasks: "Show me my tasks"
  - Complete task: "Mark the meeting as complete"
  - Update task: "Change the due date of the report to Friday"
  - Delete task: "Remove the old task"
  - Conversation persistence: Verify conversation history is maintained across sessions
  - Error handling: Test with ambiguous requests and verify proper clarification
- **Load Testing**: Test with multiple concurrent users
- **Security Testing**: Verify JWT token validation and user data isolation

## Risks & Mitigations

### e.g., OpenAI domain allowlist issues, MCP tool errors

- **OpenAI API Limitations**:
  - Risk: API rate limits or unavailability
  - Mitigation: Implement caching and fallback responses
  
- **MCP Tool Errors**:
  - Risk: Tools failing to execute properly
  - Mitigation: Implement comprehensive error handling and graceful degradation
  
- **Natural Language Processing Errors**:
  - Risk: Misinterpretation of user requests
  - Mitigation: Implement confirmation prompts for critical actions
  
- **Database Performance**:
  - Risk: Slow response times with large conversation histories
  - Mitigation: Implement pagination and caching strategies
  
- **Security Vulnerabilities**:
  - Risk: JWT token compromise or injection attacks
  - Mitigation: Implement token refresh, input validation, and security headers

## Technical Context

**Language/Version**: Python 3.11, TypeScript/JavaScript for frontend components
**Primary Dependencies**: ChatKit, FastAPI, OpenAI Agents SDK, MCP SDK, SQLModel, Neon Postgres, Better Auth (JWT)
**Storage**: Neon Postgres database with SQLModel ORM
**Testing**: pytest for backend, Jest for frontend components
**Target Platform**: Web application (Next.js frontend with FastAPI backend)
**Project Type**: Web application with frontend and backend components
**Performance Goals**: <2 seconds average response time for natural language processing, 90% accuracy in task interpretation
**Constraints**: <200ms p95 response time for API endpoints, stateless architecture for scalability, secure JWT authentication
**Scale/Scope**: Support for 10k+ concurrent users, persistent conversation history, natural language processing capabilities

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

Based on the constitution file, the following requirements must be met:

### Spec-first development
- [x] All changes must be specified before implementation
- [x] Feature specifications exist in `/specs/` directory
- [x] Implementation plan follows the specifications

### Stateless architecture
- [x] All components must be stateless for scalability
- [x] No server-side session state maintained between requests
- [x] Conversation state retrieved from database for each request
- [x] JWT tokens contain user identity and permissions

### Clean, modular code
- [x] Components are well-separated and maintainable
- [x] Clear separation between frontend and backend
- [x] MCP server handles communication between AI agent and application tools

### Traceability via specs and prompt history
- [x] All changes must be tracked
- [x] Prompt History Records (PHRs) created for all significant changes
- [x] Specifications versioned in `/specs/history/`

### Extensibility for future phases
- [x] Architecture must support future enhancements
- [x] MCP tools designed to be extensible
- [x] API endpoints designed to accommodate future features

### No manual code
- [x] All code must be generated via tools, not manually written
- [x] Code generation tools used for boilerplate code
- [x] Templates used for common patterns

### Monorepo with Spec-Kit Plus structure
- [x] Follow the established project structure
- [x] Backend in `/backend/src/` directory
- [x] Frontend in `/frontend/src/` directory
- [x] MCP server in `/mcp/` directory

### Better Auth JWT for user isolation
- [x] Use existing authentication system
- [x] JWT tokens for authentication and authorization
- [x] User data isolated by user_id

### Stateless MCP tools and chat endpoint
- [x] Ensure scalability
- [x] Tools execute statelessly
- [x] Chat endpoint maintains no server state between requests

## Post-Design Constitution Check

After implementing the design, all constitutional requirements continue to be met:

### Spec-first development
- [x] All implementation follows the specifications created in Phase III
- [x] API contracts defined in OpenAPI specification
- [x] Data models defined according to specifications

### Stateless architecture
- [x] Backend services remain stateless
- [x] MCP tools execute without maintaining state
- [x] JWT tokens contain all necessary user context

### Clean, modular code
- [x] Clear separation between frontend, backend, and MCP components
- [x] Well-defined interfaces between components
- [x] Reusable components for common functionality

### Traceability
- [x] All design decisions documented in research.md
- [x] Data models documented in data-model.md
- [x] API contracts documented in contracts/openapi.yaml

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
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
│   │   ├── task.py
│   │   ├── conversation.py
│   │   └── message.py
│   ├── services/
│   │   ├── auth.py
│   │   ├── task_service.py
│   │   ├── conversation_service.py
│   │   └── nlp_service.py
│   ├── api/
│   │   ├── auth.py
│   │   ├── chat.py
│   │   └── tasks.py
│   └── tools/
│       ├── add_task.py
│       ├── list_tasks.py
│       ├── complete_task.py
│       ├── delete_task.py
│       └── update_task.py
└── tests/

frontend/
├── src/
│   ├── components/
│   │   ├── ChatBubble.tsx
│   │   ├── InputForm.tsx
│   │   ├── LoadingSpinner.tsx
│   │   └── TaskPreview.tsx
│   ├── pages/
│   │   └── chat.tsx
│   └── services/
│       └── api.ts
└── tests/

mcp/
└── mcp_server.py

nlp/
└── ai_assistant.py
```

**Structure Decision**: Web application with separate frontend and backend components to maintain clear separation of concerns. The backend handles API endpoints, business logic, and database operations, while the frontend manages user interface and user interactions. The MCP server handles communication between the AI agent and the application tools.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |