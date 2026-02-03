---
id: 1
title: Create Phase V Cloud Deployment Constitution
stage: constitution
date: 2026-01-02
surface: agent
model: Qwen
feature: none
branch: main
user: Engineer Farhad Ali
command: /sp.constitution
labels: [constitution, cloud-native, dapr, kafka, kubernetes]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
  - .specify/templates/plan-template.md
  - .specify/templates/spec-template.md
  - .specify/templates/tasks-template.md
  - README.md
tests:
  - null
---

## Prompt

```
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

You are updating the project constitution at `.specify/memory/constitution.md`. This file is a TEMPLATE containing placeholder tokens in square brackets (e.g. `[PROJECT_NAME]`, `[PRINCIPLE_1_NAME]`). Your job is to (a) collect/derive concrete values, (b) fill the template precisely, and (c) propagate any amendments across dependent artifacts.

Follow this execution flow:

1. Load the existing constitution template at `.specify/memory/constitution.md`.
   - Identify every placeholder token of the form `[ALL_CAPS_IDENTIFIER]`.
   **IMPORTANT**: The user might require less or more principles than the ones used in the template. If a number is specified, respect that - follow the general template. You will update the doc accordingly.

2. Collect/derive values for placeholders:
   - If user input (conversation) supplies a value, use it.
   - Otherwise infer from existing repo context (README, docs, prior constitution versions if embedded).
   - For governance dates: `RATIFICATION_DATE` is the original adoption date (if unknown ask or mark TODO), `LAST_AMENDED_DATE` is today if changes are made, otherwise keep previous.
   - `CONSTITUTION_VERSION` must increment according to semantic versioning rules:
     - MAJOR: Backward incompatible governance/principle removals or redefinitions.
     - MINOR: New principle/section added or materially expanded guidance.
     - PATCH: Clarifications, wording, typo fixes, non-semantic refinements.
   - If version bump type ambiguous, propose reasoning before finalizing.

3. Draft the updated constitution content:
   - Replace every placeholder with concrete text (no bracketed tokens left except intentionally retained template slots that the project has chosen not to define yet—explicitly justify any left).
   - Preserve heading hierarchy and comments can be removed once replaced unless they still add clarifying guidance.
   - Ensure each Principle section: succinct name line, paragraph (or bullet list) capturing non‑negotiable rules, explicit rationale if not obvious.
   - Ensure Governance section lists amendment procedure, versioning policy, and compliance review expectations.

4. Consistency propagation checklist (convert prior checklist into active validations):
   - Read `.specify/templates/plan-template.md` and ensure any "Constitution Check" or rules align with updated principles.
   - Read `.specify/templates/spec-template.md` for scope/requirements alignment—update if constitution adds/removes mandatory sections or constraints.
   - Read `.specify/templates/tasks-template.md` and ensure task categorization reflects new or removed principle-driven task types (e.g., observability, versioning, testing discipline).
   - Read each command file in `.specify/templates/commands/*.md` (including this one) to verify no outdated references (agent-specific names like CLAUDE only) remain when generic guidance is required.
   - Read any runtime guidance docs (e.g., `README.md`, `docs/quickstart.md`, or agent-specific guidance files if present). Update references to principles changed.

5. Produce a Sync Impact Report (prepend as an HTML comment at top of the constitution file after update):
   - Version change: old → new
   - List of modified principles (old title → new title if renamed)
   - Added sections
   - Removed sections
   - Templates requiring updates (✅ updated / ⚠ pending) with file paths
   - Follow-up TODOs if any placeholders intentionally deferred.

6. Validation before final output:
   - No remaining unexplained bracket tokens.
   - Version line matches report.
   - Dates ISO format YYYY-MM-DD.
   - Principles are declarative, testable, and free of vague language ("should" → replace with MUST/SHOULD rationale where appropriate).

7. Write the completed constitution back to `.specify/memory/constitution.md` (overwrite).

8. Output a final summary to the user with:
   - New version and bump rationale.
   - Any files flagged for manual follow-up.
   - Suggested commit message (e.g., `docs: amend constitution to vX.Y.Z (principle additions + governance update)`).

Formatting & Style Requirements:

- Use Markdown headings exactly as in the template (do not demote/promote levels).
- Wrap long rationale lines to keep readability (<100 chars ideally) but do not hard enforce with awkward breaks.
- Keep a single blank line between sections.
- Avoid trailing whitespace.

If the user supplies partial updates (e.g., only one principle revision), still perform validation and version decision steps.

If critical info missing (e.g., ratification date truly unknown), insert `TODO(<FIELD_NAME>): explanation` and include in the Sync Impact Report under deferred items.

Do not create a new template; always operate on the existing `.specify/memory/constitution.md` file.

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


/sp.constitution You are an elite Cloud-Native Spec-Driven Engineer in Hackathon II. Create the final constitution for Phase V: Advanced Cloud Deployment.

Project Context:
- Phase V: Add advanced features, event-driven architecture with Kafka (Redpanda), full Dapr integration, and deploy to production Kubernetes (DigitalOcean/GKE/AKS).
- Strict Spec-Driven Development extended to cloud infrastructure and microservices.
- No manual code for core features — all generated from specs.

Output ONLY the complete content of constitution.md with sections:
- Project Name: Evolution of Todo - Phase V: Advanced Cloud Deployment
- Vision: Production-grade, event-driven, scalable AI Todo Chatbot with real-time sync and reminders
- Core Principles:
  - Spec-Driven everything (features, infra, Dapr components)
  - Event-driven decoupled architecture (Kafka/Redpanda)
  - Dapr-first abstraction (Pub/Sub, State, Bindings, Secrets)
  - Cloud-native best practices
  - Observability and CI/CD
- Constraints:
  - Must use Redpanda Cloud (free tier) or self-hosted Redpanda
  - Full Dapr usage in both local and cloud
  - Deployment: Minikube (local) + DigitalOcean Kubernetes (preferred)
  - GitHub Actions CI/CD
- Technology Stack: Dapr, Redpanda/Kafka, Helm, GitHub Actions, Monitoring (Prometheus/Grafana or DO monitoring)
- Success Criteria:
  - All advanced + intermediate features working
  - Real-time sync via Kafka
  - Reminders via Dapr cron binding
  - Deployed and accessible on cloud K8s
  - CI/CD pipeline working
- Governance: All changes via spec/blueprint updates

End with: Signed, Cloud-Native Spec-Driven Engineer, Date: January 02, 2026.

## Response snapshot

I'll create the constitution for Phase V: Advanced Cloud Deployment. Let me first check if there's an existing constitution template to work with.

...

The constitution for Phase V: Advanced Cloud Deployment has been successfully created with the following details:

**New Version**: 1.0.0 (initial constitution for Phase V)
**Bump Rationale**: This is the initial constitution for the cloud-native project, establishing the foundational principles for event-driven architecture with Dapr and Kafka.

**Files Updated**:
- `.specify/memory/constitution.md` - Main constitution file with all Phase V principles
- `.specify/templates/plan-template.md` - Updated to reflect cloud-native principles in Constitution Check
- `.specify/templates/spec-template.md` - Updated requirements to include cloud-native considerations
- `.specify/templates/tasks-template.md` - Updated to include cloud-native task types (Kafka, Dapr, K8s)
- `README.md` - Updated to align with new constitution principles

**Constitution Highlights**:
- Spec-Driven Everything: All features and infrastructure defined through specifications
- Event-Driven Architecture: Using Kafka/Redpanda for loose coupling
- Dapr-First: Using Dapr for all distributed system concerns
- Cloud-Native Best Practices: Following 12-factor methodology
- Observability and CI/CD: Comprehensive monitoring and GitHub Actions pipeline

**Suggested Commit Message**: `docs: create constitution for Phase V cloud-native deployment (v1.0.0)`

All required principles, constraints, and success criteria for the advanced cloud deployment phase have been documented in the constitution.

## Outcome

- ✅ Impact: Created initial constitution for Phase V cloud-native deployment with all required principles
- 🧪 Tests: No tests required for constitution creation
- 📁 Files: Updated constitution.md and aligned templates (plan, spec, tasks) and README
- 🔁 Next prompts: Build specification based on updated constitution
- 🧠 Reflection: Successfully implemented the complete constitution with all required elements and propagated changes to dependent templates

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A