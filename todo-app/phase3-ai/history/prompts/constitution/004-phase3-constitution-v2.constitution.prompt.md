---
id: 004-phase3-constitution-v2
stages: constitution
date: 2026-01-28
surface: agent
model: claude-sonnet-4-5
feature: phase3-ai-chatbot
branch: 002-ai-chatbot
user: Engineered
labels: [constitution, phase3, governance]
title: Amend Phase III Constitution to v2.0.0
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - None
---

## Prompt

# Phase III – Todo AI Chatbot Constitution

## Core Principles
1. The system MUST be stateless at the server level
2. All state MUST be persisted in Neon PostgreSQL
3. AI agents MUST interact with the system ONLY via MCP tools
4. MCP tools MUST be stateless and database-backed
5. All functionality MUST be spec-driven (no manual coding)

## Architecture Mandates
- FastAPI is orchestration layer only
- MCP Server is the sole interface for task operations
- OpenAI Agents SDK controls reasoning and tool selection
- Conversation history is stored and retrieved per request

## Enforcement Rule
If behavior deviates from spec, update the spec — never hotfix code.

## Response snapshot

Successfully updated constitution from v1.0.2 to v2.0.0 (MAJOR version bump). The constitution was completely rewritten to focus on concise, enforceable principles rather than detailed specifications.

Key changes:
- Replaced verbose architecture documentation with 5 core principles
- Added explicit enforcement rule: "If behavior deviates from spec, update the spec — never hotfix code"
- Maintained Phase III scope: stateless architecture, MCP tools, database persistence
- Simplified structure while preserving all architectural requirements

Changes made to:
- `.specify/memory/constitution.md`: Complete rewrite focusing on enforcement
- Version bump: 1.0.2 → 2.0.0 (MAJOR - fundamental restructuring of governance approach)
- Last amended date: 2026-01-28

The constitution now provides clear, testable rules that can be enforced during compliance reviews.

## Outcome

- ✅ Impact: Amended constitution v2.0.0 with Phase III principles
- 🧪 Tests: None
- 📁 Files: Modified 1 file (.specify/memory/constitution.md)
- 🔁 Next prompts: Continue with /sp.specify for Phase III chatbot features
- 🧠 Reflection: The concise enforcement-focused format is more maintainable than detailed specifications in the constitution file

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Not applicable
- Prompt variant (if applicable): None
- Next experiment (smallest change to try): Apply similar concise format to other governance documents if effective
