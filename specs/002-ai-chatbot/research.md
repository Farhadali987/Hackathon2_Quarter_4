# Technology Research & Decisions

**Feature**: AI-Powered Todo Chatbot
**Date**: 2026-01-27
**Status**: Complete

## Overview

This document captures the technology research and architectural decisions made during the planning phase for the Phase III Todo AI Chatbot. All decisions align with the constitutional principles and address the functional requirements from the specification.

## Research Area 1: OpenAI Agents SDK Integration

### Decision: Use OpenAI Agents SDK with MCP Tool Integration

**Rationale**:
- OpenAI Agents SDK provides native support for tool calling, which aligns perfectly with our MCP tool architecture
- Built-in conversation context management handles token limits and history automatically
- Robust natural language understanding capabilities meet our 95% accuracy target (FR-017 to FR-023)
- Official SDK ensures compatibility with OpenAI API updates and best practices

**Alternatives Considered**:
1. **Custom NLP with spaCy/NLTK**: Rejected because these libraries lack the sophisticated intent recognition needed for natural language task management. Would require extensive custom training and pattern matching.
2. **LangChain**: Rejected as overly complex for our use case. LangChain provides many features we don't need (document loaders, vector stores, chains), adding unnecessary dependencies and complexity.
3. **OpenAI Chat Completions API (direct)**: Rejected because it requires manual tool calling implementation and conversation management, which the Agents SDK handles automatically.

**Implementation Details**:
- Configure agent with MCP tools as available functions
- Set system prompt with task management instructions from constitution
- Implement conversation context retrieval from database before each agent invocation
- Handle token limit errors by truncating older messages (keep recent 20 messages)
- Implement retry logic with exponential backoff for API failures (3 retries, 1s/2s/4s delays)

**Best Practices**:
- Use structured outputs for tool calls to ensure consistent JSON responses
- Implement streaming responses for better UX (show typing indicators)
- Cache agent configuration to avoid repeated initialization
- Monitor token usage and implement cost controls (max 4000 tokens per request)

## Research Area 2: MCP Server Implementation

### Decision: Use Official MCP SDK with Stateless Tool Pattern

**Rationale**:
- Official MCP SDK ensures compliance with MCP protocol standards
- Stateless tool pattern aligns with Constitution Principle #2 (Stateless Server Architecture)
- Each tool is independently testable and composable
- Clear separation between AI logic (agent) and data operations (tools)

**Alternatives Considered**:
1. **Custom tool protocol**: Rejected because reinventing the wheel adds maintenance burden and lacks community support
2. **Direct database access from agent**: Rejected as it violates Constitution Principle #5 (Component Responsibility Isolation)
3. **Monolithic task service**: Rejected because it's less flexible and harder to test individual operations

**Implementation Details**:
- Each MCP tool is a Python function with type hints for input/output validation
- Tools accept user_id as first parameter to enforce user isolation
- Tools return structured JSON with consistent schema (status, message, data)
- Tools use database session from dependency injection (no global state)
- Tools implement idempotency where applicable (e.g., completing already-completed task returns success)

**Tool Schema Pattern**:
```python
@mcp_tool
def add_task(user_id: UUID, title: str, description: Optional[str] = None,
             priority: Optional[str] = None, due_date: Optional[datetime] = None,
             tags: Optional[List[str]] = None) -> Dict[str, Any]:
    # Validate inputs
    # Perform database operation
    # Return structured response
    return {
        "task_id": str(task.id),
        "title": task.title,
        "status": "created",
        "message": f"Task '{task.title}' created successfully"
    }
```

**Best Practices**:
- Validate all inputs before database operations
- Use database transactions for data consistency
- Log all tool executions with parameters and results
- Return user-friendly error messages for failures
- Implement proper exception handling with specific error types

## Research Area 3: Stateless Architecture Patterns

### Decision: Database-Backed Conversation State with No Server Memory

**Rationale**:
- Enables horizontal scaling without session affinity (Constitution Principle #2)
- Ensures conversation persistence across server restarts (Constitution Principle #3)
- Simplifies deployment (no Redis or memcached needed)
- Provides audit trail of all interactions (FR-033)

**Alternatives Considered**:
1. **In-memory session storage**: Rejected due to scaling limitations and state loss on restart
2. **Redis-backed sessions**: Rejected as unnecessary complexity when database already stores conversation data
3. **Sticky sessions with load balancer**: Rejected as it complicates deployment and reduces fault tolerance

**Implementation Details**:
- Store all messages (user and assistant) in database immediately after generation
- Retrieve conversation history on each request (last 20 messages for context)
- Pass conversation history to OpenAI Agents SDK as context
- No server-side session storage or in-memory state
- Use database connection pooling for performance (min 5, max 20 connections)

**Conversation Retrieval Pattern**:
```python
async def get_conversation_context(conversation_id: UUID, user_id: UUID) -> List[Message]:
    # Retrieve last 20 messages for this conversation
    messages = await db.query(Message).filter(
        Message.conversation_id == conversation_id,
        Message.user_id == user_id
    ).order_by(Message.created_at.desc()).limit(20).all()
    return list(reversed(messages))  # Chronological order
```

**Best Practices**:
- Index conversation_id and user_id for fast retrieval
- Implement pagination for conversation history UI
- Archive old conversations (>30 days) to separate table for performance
- Use database read replicas for conversation history queries if needed

## Research Area 4: Better Auth JWT Integration

### Decision: FastAPI Dependency Injection for JWT Validation

**Rationale**:
- FastAPI dependency injection provides clean, testable middleware pattern
- Better Auth JWT validation is standard and well-documented
- Automatic 401 responses for invalid tokens (FR-015)
- User identity extraction from JWT claims is straightforward

**Alternatives Considered**:
1. **Session-based authentication**: Rejected as incompatible with stateless architecture
2. **API keys**: Rejected as less secure and harder to manage (no expiration, harder to revoke)
3. **Custom JWT validation**: Rejected because Better Auth provides this out of the box

**Implementation Details**:
- Create FastAPI dependency that validates JWT and extracts user_id
- Apply dependency to all protected routes
- Return 401 with clear error message for invalid/missing tokens
- Handle token expiration gracefully (return 401 with "token_expired" error code)
- Extract user_id from JWT claims and pass to downstream services

**JWT Validation Pattern**:
```python
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

security = HTTPBearer()

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> UUID:
    try:
        # Validate JWT with Better Auth
        payload = verify_jwt(credentials.credentials)
        user_id = UUID(payload["sub"])
        return user_id
    except InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication token"
        )
```

**Best Practices**:
- Cache JWT validation results for short period (30 seconds) to reduce overhead
- Implement token refresh endpoint for seamless user experience
- Log authentication failures for security monitoring (FR-035)
- Use HTTPS only for all API communication

## Research Area 5: Neon PostgreSQL Optimization

### Decision: Connection Pooling with Optimized Indexes

**Rationale**:
- Neon PostgreSQL is serverless and requires connection pooling for performance
- Proper indexing ensures fast queries for user isolation and conversation retrieval
- Connection pooling reduces latency and handles concurrent requests efficiently

**Alternatives Considered**:
1. **Direct connections without pooling**: Rejected due to high latency and connection overhead
2. **PgBouncer proxy**: Rejected as Neon provides built-in connection pooling
3. **Read replicas**: Deferred to production scaling phase (not needed initially)

**Implementation Details**:
- Use SQLAlchemy async engine with connection pooling (min 5, max 20 connections)
- Create indexes on frequently queried columns (user_id, conversation_id, created_at)
- Use composite indexes for common query patterns (user_id + completed for tasks)
- Implement query timeout (5 seconds) to prevent long-running queries
- Use prepared statements for parameterized queries (SQL injection prevention)

**Index Strategy**:
```sql
-- Task indexes
CREATE INDEX idx_tasks_user_id ON tasks(user_id);
CREATE INDEX idx_tasks_user_completed ON tasks(user_id, completed);
CREATE INDEX idx_tasks_user_priority ON tasks(user_id, priority);
CREATE INDEX idx_tasks_due_date ON tasks(due_date) WHERE due_date IS NOT NULL;

-- Conversation indexes
CREATE INDEX idx_conversations_user_id ON conversations(user_id);
CREATE INDEX idx_conversations_created_at ON conversations(created_at);

-- Message indexes
CREATE INDEX idx_messages_conversation_id ON messages(conversation_id);
CREATE INDEX idx_messages_user_id ON messages(user_id);
CREATE INDEX idx_messages_created_at ON messages(created_at);
```

**Best Practices**:
- Monitor query performance with EXPLAIN ANALYZE
- Use database connection pooling with health checks
- Implement connection retry logic for transient failures
- Archive old data (>30 days) to maintain performance
- Use database migrations (Alembic) for schema changes

## Additional Technology Decisions

### Frontend: ChatKit UI with React

**Decision**: Use ChatKit UI components for conversational interface

**Rationale**:
- Pre-built chat components reduce development time
- Professional UX out of the box
- Easy integration with Better Auth
- Responsive design for mobile and desktop

**Implementation**: ChatKit components with custom API service for backend communication

### Testing: pytest with pytest-asyncio

**Decision**: Use pytest for all backend testing

**Rationale**:
- Industry standard for Python testing
- Excellent async support with pytest-asyncio
- Rich plugin ecosystem (coverage, fixtures, mocking)
- Clear test organization and reporting

**Implementation**: Unit tests, integration tests, and contract tests with >85% coverage target

### Deployment: Docker + Kubernetes

**Decision**: Containerize all services for Kubernetes deployment

**Rationale**:
- Enables horizontal scaling (Constitution requirement)
- Consistent environments across dev/staging/production
- Easy rollback and blue-green deployments
- Integrates with monitoring and logging tools

**Implementation**: Dockerfiles for backend and MCP server, Kubernetes manifests for orchestration

## Summary of Key Decisions

| Area | Decision | Primary Rationale |
|------|----------|-------------------|
| AI/NLP | OpenAI Agents SDK | Native tool calling, conversation management, 95% accuracy |
| MCP Tools | Official MCP SDK with stateless pattern | Protocol compliance, component isolation, testability |
| Architecture | Database-backed stateless design | Horizontal scaling, persistence, no session affinity |
| Authentication | Better Auth JWT with FastAPI dependencies | Standard, secure, clean middleware pattern |
| Database | Neon PostgreSQL with connection pooling | Serverless, optimized indexes, user isolation |
| Frontend | ChatKit UI with React | Pre-built components, professional UX, fast development |
| Testing | pytest with pytest-asyncio | Industry standard, async support, rich ecosystem |
| Deployment | Docker + Kubernetes | Horizontal scaling, consistent environments, easy rollback |

## Next Steps

1. Generate data-model.md with detailed database schema
2. Generate API contracts in contracts/ directory
3. Generate quickstart.md with developer setup instructions
4. Proceed to /sp.tasks for implementation task generation
