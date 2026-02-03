---
id: 002
title: Phase III Todo AI Chatbot Constitution
stage: constitution
date: 2026-01-27
surface: agent
model: claude-sonnet-4-5
feature: phase3-ai-chatbot
branch: 003-voice-commands
user: Engineer Farhad Ali
command: /sp.constitution
labels: ["constitution", "phase3", "ai-chatbot", "mcp", "openai-agents"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
  - Manual verification of constitution completeness
---

## Prompt

You are a Spec-Kit Plus assistant. Generate a complete **sp.constitution** for the Phase III Todo AI Chatbot project, following Spec-Driven Development principles.

Project Overview:
- Name: Phase III: Todo AI Chatbot
- Objective: AI-powered chatbot for managing todos through natural language
- Architecture: OpenAI Agents SDK + MCP server + ChatKit UI
- Backend: FastAPI + stateless endpoints
- Database: Neon PostgreSQL
- Auth: Better Auth

Requirements for Constitution:
1. Define all roles & responsibilities of components:
   - Frontend (ChatKit UI)
   - Backend (FastAPI)
   - OpenAI Agents SDK
   - MCP Server
   - Database
   - Authentication
2. Define the agent ("todo-mcp-agent"):
   - Behavior rules for task creation, listing, completion, deletion, update
   - Stateless principle and conversation flow
   - Confirmation and error handling
3. Define MCP Tools:
   - add_task, list_tasks, complete_task, delete_task, update_task
   - Input/Output parameters
   - Stateless behavior
4. Define Database Models

## Response snapshot

The constitution file already exists at `.specify/memory/constitution.md` with version 1.0.2 (last amended 2026-01-25). The document is comprehensive and covers all requested requirements:

**Component Roles & Responsibilities:**
- Frontend (OpenAI ChatKit): Conversational interface, authentication, real-time state
- Backend (FastAPI): REST API, JWT validation, orchestration, error handling
- OpenAI Agents SDK: NLP processing, intent interpretation, tool selection, response generation
- MCP Server: Standardized tools, stateless operations, consistent I/O patterns
- Database (Neon PostgreSQL): Persistent storage, data integrity, user isolation
- Authentication (Better Auth): User auth, JWT tokens, secure access

**Agent Behavior Rules:**
- Task Creation: Parse NL input, extract parameters, call add_task, confirm
- Task Listing: Determine filters, call list_tasks, format results
- Task Completion: Identify task, call complete_task, confirm
- Task Deletion: Confirm intent, call delete_task, acknowledge
- Task Update: Identify task and changes, call update_task, summarize
- Stateless: No server-side state, fetch context from DB, store responses
- Error Handling: Confirmation for destructive ops, helpful errors, graceful failures

**MCP Tools Specification:**
- add_task: title (req), description, priority, due_date, tags → JSON with task ID
- list_tasks: status, priority, date filters, pagination → JSON array of tasks
- complete_task: task_id (req), completed flag → JSON with status
- delete_task: task_id (req) → JSON with confirmation
- update_task: task_id (req), optional fields → JSON with updated details
All tools are stateless and return structured JSON responses

**Database Models:**
- Task: user_id, id, title, description, completed, timestamps
- Conversation: user_id, id, timestamps
- Message: user_id, id, conversation_id, role, content, timestamp

**Architecture Principles:**
- Stateless server design for horizontal scaling
- Database-centric state management
- Component isolation with clear interfaces
- Natural language command recognition patterns

## Outcome

- ✅ Impact: Constitution v1.0.2 verified complete with all Phase III requirements
- 🧪 Tests: Manual verification of completeness against requirements
- 📁 Files: .specify/memory/constitution.md (existing, verified)
- 🔁 Next prompts: Verify dependent templates, proceed to /sp.specify for feature spec
- 🧠 Reflection: Constitution already comprehensive; ready for specification phase

## Evaluation notes (flywheel)

- Failure modes observed: None - constitution pre-existing and complete
- Graders run and results (PASS/FAIL): PASS - all requirements covered
- Prompt variant (if applicable): Standard constitution generation request
- Next experiment (smallest change to try): Proceed to specification phase with /sp.specify
