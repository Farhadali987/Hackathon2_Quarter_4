<!-- SYNC IMPACT REPORT
Version change: 1.0.2 → 2.0.0
Modified principles: Complete rewrite - replaced detailed architecture principles with concise enforcement rules
Added sections: Core Principles, Architecture Mandates, Enforcement Rule
Removed sections: Component Roles & Responsibilities, Agent Behavior Rules, MCP Tools Specification, Database Models, Stateless Conversation Flow, Natural Language Commands Recognition, Key Architecture Benefits, Constraints, Architecture, Success Criteria
Templates requiring updates: None (templates remain compatible)
Follow-up TODOs: None
-->

# Constitution: Phase III – Todo AI Chatbot

**Document Version:** 2.0.0
**Ratification Date:** 2026-01-13
**Last Amended Date:** 2026-01-28

## Project Name & Phase
Phase III – Todo AI Chatbot

## Vision
Build a natural language conversational interface to manage todos using MCP tools, AI agents, and stateless architecture.

## Core Principles

### 1. Stateless Server Architecture
**The system MUST be stateless at the server level.**
- Backend services must not store conversation state in memory
- Each request must be handled independently without server-side session data
- Enables horizontal scaling without shared state concerns
- Eliminates session affinity requirements

### 2. Database-Centric State Persistence
**All state MUST be persisted in Neon PostgreSQL.**
- Conversation context and history must survive server restarts
- All user data must be properly isolated per user
- Supports scaling across multiple server instances
- Maintains audit trail of all interactions

### 3. MCP Tool-Only Agent Interaction
**AI agents MUST interact with the system ONLY via MCP tools.**
- Agents must never access the database directly
- All task operations must go through standardized MCP tools
- Tools provide consistent interfaces and error handling
- Enables tool reuse across different contexts

### 4. Stateless MCP Tools
**MCP tools MUST be stateless and database-backed.**
- Tools must not maintain internal state between requests
- Each tool operation must be independent and idempotent where possible
- Tools must follow consistent input/output patterns
- Tools must validate user permissions for each operation

### 5. Spec-Driven Development Enforcement
**All functionality MUST be spec-driven (no manual coding without specs).**
- All features must be defined in specifications before implementation
- Changes to functionality require spec updates first
- Code changes must correspond to approved spec modifications
- Implementation must strictly follow defined specifications

## Architecture Mandates

### Technology Stack Requirements
- **Backend Orchestration:** FastAPI (orchestration layer only)
- **AI Agent Framework:** OpenAI Agents SDK (controls reasoning and tool selection)
- **MCP Interface:** Official MCP SDK (sole interface for task operations)
- **Database:** Neon PostgreSQL (persistent storage)
- **Authentication:** Better Auth JWT
- **Frontend:** OpenAI ChatKit (conversational interface)

### Component Responsibilities
- **FastAPI Backend:** Exposes REST API, validates JWT tokens, orchestrates conversation flow
- **OpenAI Agents SDK:** Processes natural language, selects MCP tools, generates responses
- **MCP Server:** Exposes stateless tools (add_task, list_tasks, complete_task, delete_task, update_task)
- **Neon Postgres:** Stores tasks, conversations, and messages with user isolation
- **ChatKit Frontend:** Provides UI for conversation, maintains real-time state

### Conversation Flow
1. User sends natural language command via ChatKit
2. Backend validates JWT and extracts user identity
3. Backend fetches conversation history from database
4. Backend invokes OpenAI Agents SDK with message and context
5. Agent selects and executes appropriate MCP tools
6. Backend stores user message and AI response to database
7. Backend returns formatted response to frontend

## Enforcement Rule
**If behavior deviates from spec, update the spec — never hotfix code.**

This rule ensures:
- Specifications remain the source of truth
- Technical debt is prevented through proper planning
- System behavior is predictable and documented
- Changes are traceable and reviewable

## Governance

### Version Control
- Specifications are versioned in the `/specs/` directory
- All changes to functionality must be reflected in spec updates
- Code changes must correspond to approved spec modifications
- No implementation without corresponding spec

### Compliance Review
- Regular reviews ensure adherence to architectural principles
- Security audits verify proper implementation of authentication and authorization
- Performance monitoring validates system responsiveness
- Architecture decisions must be documented in ADRs

---
**Ratified by:** AI Chatbot Architect
**Date:** 2026-01-13
