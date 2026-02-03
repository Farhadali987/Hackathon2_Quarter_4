---
id: 003
title: AI Chatbot Plan
stage: plan
date: 2026-01-13
surface: agent
model: gpt-4o
feature: ai-chatbot
branch: 002-ai-chatbot
user: engineer-farhad
command: /sp.plan
labels: [plan, ai-chatbot, phase3]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - specs/002-ai-chatbot/plan.md
 - specs/002-ai-chatbot/research.md
 - specs/002-ai-chatbot/data-model.md
 - specs/002-ai-chatbot/quickstart.md
 - specs/002-ai-chatbot/contracts/openapi.yaml
tests:
 - none
---

## Prompt

Execute /sp.plan for Phase III.

Reference:
- @constitution.md
- All @specs/*

Output complete plan.md with:

1. Monorepo Updates: Add MCP folder, ChatKit config
2. Authentication: Reuse Phase II Better Auth JWT, protect /api/{user_id}/chat
3. Database: New tables (Conversation, Message), migration steps
4. MCP Server: Stateless tools implementation (SQLModel queries)
5. Agent Logic: OpenAI Agents SDK runner, tool calling, history from DB
6. Chat Endpoint: FastAPI POST route, fetch history, run agent, save response
7. Frontend: OpenAI ChatKit setup, domain allowlist instructions
8. Implementation Order: DB → MCP tools → Agent → Chat endpoint → ChatKit
9. Testing: Natural language commands, conversation resume
10. Risks: Tool calling failures, token limits, domain allowlist

Make plan sequential and AI-friendly.

## Response snapshot

Successfully executed /sp.plan for Phase III AI-Powered Todo Chatbot. Created complete implementation plan with:

1. specs/002-ai-chatbot/plan.md - Complete implementation plan with technical context, constitution check, project structure, and phased implementation
2. specs/002-ai-chatbot/research.md - Research findings on OpenAI Agents SDK, MCP implementation, conversation context management, JWT token propagation, and domain allowlisting
3. specs/002-ai-chatbot/data-model.md - Detailed data model for Task, Conversation, and Message entities with fields, relationships, validation rules, and indexes
4. specs/002-ai-chatbot/contracts/openapi.yaml - OpenAPI specification for the chat endpoint with request/response schemas and authentication
5. specs/002-ai-chatbot/quickstart.md - Step-by-step guide for setting up and running the AI chatbot feature

The plan follows the constitution principles of stateless architecture, conversation state in database, and reusable MCP tools. It includes all requested elements: monorepo updates, authentication approach, database schema, MCP server implementation, agent logic, chat endpoint, frontend setup, implementation order, testing considerations, and risk assessment.

## Outcome

- ✅ Impact: Complete implementation plan created with all required components
- 🧪 Tests: none
- 📁 Files: 5 specification files created across documentation and contracts
- 🔁 Next prompts: Proceed with task breakdown based on this plan
- 🧠 Reflection: Plan is comprehensive and follows the sequential, AI-friendly approach requested

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin task breakdown using /sp.tasks