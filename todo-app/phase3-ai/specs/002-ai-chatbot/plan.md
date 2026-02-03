# Implementation Plan: AI-Powered Todo Chatbot

**Branch**: `002-ai-chatbot` | **Date**: 2026-01-13 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/002-ai-chatbot/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implementation of a natural language conversational interface for managing todos using MCP tools. The system will leverage OpenAI Agents SDK to process natural language commands and execute corresponding MCP tools for task management. The architecture follows a stateless design with conversation state persisted in the database.

## Technical Context

**Language/Version**: Python 3.11
**Primary Dependencies**: FastAPI, OpenAI Agents SDK, Official MCP SDK, SQLModel, Neon Postgres, Better Auth
**Storage**: Neon Postgres database with SQLAlchemy ORM
**Testing**: pytest for unit and integration tests
**Target Platform**: Web application with browser client
**Project Type**: Web (monorepo with frontend and backend components)
**Performance Goals**: <3 second response time for natural language processing, 95% accuracy in command interpretation
**Constraints**: Must follow stateless architecture, JWT authentication required for all endpoints, conversation state stored in database
**Scale/Scope**: Support for multiple concurrent users with isolated conversation contexts

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

The following constitutional principles must be validated for compliance:

- **Strict Spec-Driven Development**: All features must be defined in specifications before implementation
- **Stateless Server Architecture**: Backend services must not store conversation state in memory
- **Conversation State in Database**: All conversation context and history must be persisted in Neon Postgres
- **Reusable MCP Tools**: MCP tools for task management must be designed for reuse across different contexts

## Compliance Verification

- [x] Specification completeness and testability validated
- [x] Stateless architecture implemented (no server-side session data)
- [x] Conversation state stored in database (not server memory)
- [x] MCP tools designed for reuse with consistent interfaces
- [x] All API endpoints validate JWT tokens
- [x] User data properly isolated by user_id

## Project Structure

### Documentation (this feature)

```text
specs/002-ai-chatbot/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
# Web application with frontend and backend components
backend/
├── src/
│   ├── models/          # SQLModel definitions for Task, Conversation, Message
│   ├── services/        # Business logic for chat processing and agent operations
│   ├── mcp/             # MCP tools for task management
│   ├── agents/          # OpenAI Agent integration and logic
│   └── api/             # FastAPI routes including the chat endpoint
└── tests/

frontend/
├── src/
│   ├── components/      # ChatKit integration components
│   ├── pages/           # Chat interface page
│   └── services/        # API communication services
└── tests/

mcp/
├── mcp_server.py        # MCP server implementation
└── tools/               # Individual MCP tools
```

**Structure Decision**: Web application structure selected to accommodate both the backend API services and the frontend ChatKit integration.

## Phase 0: Research & Unknown Resolution

### Research Tasks Identified

1. **OpenAI Agents SDK Integration**: How to properly integrate with the OpenAI Agents SDK for natural language processing
2. **MCP SDK Implementation**: Best practices for implementing stateless MCP tools
3. **Conversation Context Management**: Techniques for maintaining conversation state in a stateless architecture
4. **JWT Token Propagation**: How to properly pass JWT tokens through the agent system
5. **Domain Allowlisting for ChatKit**: Configuration requirements for production deployment

## Phase 1: Design & Contracts

### Data Model Design

The system will implement three primary data models:
- **Task**: Existing model extended with additional fields for AI interactions
- **Conversation**: Tracks conversation threads with metadata
- **Message**: Stores individual messages within conversations

### API Contract Design

The primary endpoint will be:
- `POST /api/{user_id}/chat`: Process natural language input and return AI-generated response

Authentication will be handled via JWT tokens in the Authorization header.

### Quickstart Guide

1. Set up environment variables for OpenAI, database, and authentication
2. Run database migrations to create new tables
3. Start the backend server
4. Configure ChatKit frontend with proper domain allowlisting
5. Test natural language commands through the UI

## Phase 2: Implementation Plan

1. **Database Layer**: Implement Conversation and Message models with proper relationships
2. **MCP Tools**: Create stateless tools for task management operations
3. **Agent Logic**: Implement OpenAI Agent integration with tool calling
4. **Chat Endpoint**: Create the authenticated chat endpoint
5. **Frontend Integration**: Set up ChatKit with proper authentication flow
6. **Testing**: Implement tests for natural language processing and conversation persistence

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| (None) | (None) | (None) |
