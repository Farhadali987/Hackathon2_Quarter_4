---
id: 2
title: Create Phase IV Deployment Plan
stage: plan
date: 2026-01-02
surface: agent
model: gpt-4o
feature: k8s-deployment
branch: 001-k8s-deployment
user: Engineer Farhad Ali
command: /sp.plan
labels: ["plan", "k8s", "todo-app", "infrastructure", "docker", "helm", "kubernetes", "ai-agents"]
links:
  spec: specs/infrastructure/overview.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/infrastructure/plan.md
 - specs/infrastructure/research.md
 - specs/infrastructure/data-model.md
 - specs/infrastructure/quickstart.md
 - specs/infrastructure/contracts/backend-api-contract.md
 - history/prompts/infrastructure/2-create-phase-iv-deployment.plan.prompt.md
tests:
 - none
---

## Prompt

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

1. **Setup**: Run `.specify/scripts/powershell/setup-plan.ps1 -Json` from repo root and parse JSON for FEATURE_SPEC, IMPL_PLAN, SPECS_DIR, BRANCH. For single quotes in args like "I'm Groot", use escape syntax: e.g 'I'\''m Groot' (or double-quote if possible: "I'm Groot").

2. **Load context**: Read FEATURE_SPEC and `.specify/memory/constitution.md`. Load IMPL_PLAN template (already copied).

3. **Execute plan workflow**: Follow the structure in IMPL_PLAN template to:
   - Fill Technical Context (mark unknowns as "NEEDS CLARIFICATION")
   - Fill Constitution Check section from constitution
   - Evaluate gates (ERROR if violations unjustified)
   - Phase 0: Generate research.md (resolve all NEEDS CLARIFICATION)
   - Phase 1: Generate data-model.md, contracts/, quickstart.md
   - Phase 1: Update agent context by running the agent script
   - Re-evaluate Constitution Check post-design

4. **Stop and report**: Command ends after Phase 2 planning. Report branch, IMPL_PLAN path, and generated artifacts.

## Phases

### Phase 0: Outline & Research

1. **Extract unknowns from Technical Context** above:
   - For each NEEDS CLARIFICATION → research task
   - For each dependency → best practices task
   - For each integration → patterns task

2. **Generate and dispatch research agents**:

   ```text
   For each unknown in Technical Context:
     Task: "Research {unknown} for {feature context}"
   For each technology choice:
     Task: "Find best practices for {tech} in {domain}"
   ```

3. **Consolidate findings** in `research.md` using format:
   - Decision: [what was chosen]
   - Rationale: [why chosen]
   - Alternatives considered: [what else evaluated]

**Output**: research.md with all NEEDS CLARIFICATION resolved

### Phase 1: Design & Contracts

**Prerequisites:** `research.md` complete

1. **Extract entities from feature spec** → `data-model.md`:
   - Entity name, fields, relationships
   - Validation rules from requirements
   - State transitions if applicable

2. **Generate API contracts** from functional requirements:
   - For each user action → endpoint
   - Use standard REST/GraphQL patterns
   - Output OpenAPI/GraphQL schema to `/contracts/`

3. **Agent context update**:
   - Run `.specify/scripts/powershell/update-agent-context.ps1 -AgentType qwen`
   - These scripts detect which AI agent is in use
   - Update the appropriate agent-specific context file
   - Add only new technology from current plan
   - Preserve manual additions between markers

**Output**: data-model.md, /contracts/*, quickstart.md, agent-specific file

## Key rules

- Use absolute paths
- ERROR on gate failures or unresolved clarifications

---

As the main request completes, you MUST create and complete a PHR (Prompt History Record) using agent‑native tools when possible.

1) Determine Stage
   - Stage: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

2) Generate Title and Determine Routing:
   - Generate Title: 3–7 words (slug for filename)
   - Route is automatically determined by stage:
     - `constitution` → `history/prompts/constitution/`
     - Feature stages → `history/prompts/<feature-name>/` (spec, plan, tasks, red, green, refactor, explainer, misc)
     - `general` → `history/prompts/general/`

3) Create and Fill PHR (Shell first; fallback agent‑native)
   - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
   - Open the file and fill remaining placeholders (YAML + body), embedding full PROMPT_TEXT (verbatim) and concise RESPONSE_TEXT.
   - If the script fails:
     - Read `.specify/templates/phr-template.prompt.md` (or `templates/…`)
     - Allocate an ID; compute the output path based on stage from step 2; write the file
     - Fill placeholders and embed full PROMPT_TEXT and concise RESPONSE_TEXT

4) Validate + report
   - No unresolved placeholders; path under `history/prompts/` and matches stage; stage/title/date coherent; print ID + path + stage + title.
   - On failure: warn, don't block. Skip only for `/sp.phr`.


/sp.plan Execute /sp.plan to create a detailed AI-assisted deployment plan for Phase IV.

Reference:
- @constitution.md
- All @specs/infrastructure/* files

Output the complete plan.md with sections:

1. Prerequisites – Docker Desktop, Minikube, Helm, kubectl-ai, kagent, Gordon setup
2. Containerization Strategy – Use Gordon for Dockerfile generation/build
3. Helm Chart Strategy – Use kubectl-ai or kagent to generate/modify charts
4. Deployment Phases:
   - Build images (Gordon)
   - Create Helm charts
   - Start Minikube
   - Install Helm releases
   - Verify deployment
5. AI Agent Workflow:
   - Gordon commands (e.g., "build multi-stage image for FastAPI backend")
   - kubectl-ai commands (e.g., "deploy frontend with 2 replicas")
   - kagent commands (e.g., "optimize resource usage")
6. Fallback Plan – If Gordon/kubectl-ai unavailable, use standard CLI
7. Access Methods – port-forward, minikube service, ingress
8. Risks & Mitigations – Port conflicts, resource limits, AI agent availability

Make plan actionable, sequential, and AI-first.

## Response snapshot

I'll execute the `/sp.plan` command to create a detailed AI-assisted deployment plan for Phase IV. Let me start by running the setup script to get the necessary information.

...

## Outcome

- ✅ Impact: Created comprehensive implementation plan for Phase IV Kubernetes deployment
- 🧪 Tests: none
- 📁 Files: Created plan.md with all required sections, research.md, data-model.md, quickstart.md, and API contract
- 🔁 Next prompts: Ready for task breakdown with `/sp.tasks`
- 🧠 Reflection: Successfully created detailed plan following constitution principles and AI-first approach

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Not applicable
- Prompt variant (if applicable): Not applicable
- Next experiment (smallest change to try): Not applicable