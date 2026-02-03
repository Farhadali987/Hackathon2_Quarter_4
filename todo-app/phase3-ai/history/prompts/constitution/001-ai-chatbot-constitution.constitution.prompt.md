---
id: 001
title: AI Chatbot Constitution
stage: constitution
date: 2026-01-13
surface: agent
model: gpt-4o
feature: phase3-ai-chatbot
branch: main
user: engineer-farhad
command: /sp.constitution
labels: [constitution, ai-chatbot, phase3]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

Create the complete constitution.md specifically for Phase III: AI-Powered Todo Chatbot.

Include:
- Project Name & Phase
- Vision: Build a natural language conversational interface to manage todos using MCP tools
- Core Principles: Strict Spec-Driven Development, Stateless server, Conversation state in DB, Reusable MCP tools
- Constraints: Use OpenAI ChatKit (frontend), FastAPI (backend), OpenAI Agents SDK, Official MCP SDK, Neon Postgres, Better Auth JWT
- Architecture: Stateless chat endpoint, MCP tools for task CRUD, agent confirms actions
- Success Criteria: Natural language commands work (add/list/complete/delete/update), conversation persists after restart, 401 on invalid JWT
- Governance: Specs versioned, prompts logged in QWEN.md

Output ONLY the full markdown content of constitution.md.

## Response snapshot

Updated the constitution.md file for Phase III: AI-Powered Todo Chatbot with the following sections:
- Project Name & Phase
- Vision
- Core Principles (Spec-Driven Development, Stateless Architecture, Conversation State in DB, Reusable MCP Tools)
- Constraints (Technology stack and architecture/security constraints)
- Architecture (System components and data flow)
- Success Criteria (Functional and non-functional requirements)
- Governance (Version control, prompt logging, and compliance review)

The file now contains a comprehensive constitution with a sync impact report at the top.

## Outcome

- ✅ Impact: Created new constitution for Phase III AI Chatbot with all required elements
- 🧪 Tests: none
- 📁 Files: .specify/memory/constitution.md updated
- 🔁 Next prompts: Proceed with spec creation for Phase III
- 🧠 Reflection: The constitution now properly defines the guiding principles for the AI chatbot development phase

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin spec development based on this constitution