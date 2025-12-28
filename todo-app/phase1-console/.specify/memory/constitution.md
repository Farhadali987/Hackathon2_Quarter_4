# Todo App Constitution

## Core Principles

### I. Clean Architecture
The application must follow clean architecture principles with clear separation of concerns. Business logic is independent of frameworks, UI, database, or external agencies. The architecture consists of entities, use cases, interface adapters, and frameworks.

### II. Command-Line Interface
The application provides a command-line interface as the primary interaction method. All operations must be accessible through CLI commands with clear, consistent syntax and helpful error messages.

### III. Test-First (NON-NEGOTIABLE)
Test-driven development is mandatory: Tests written → User approved → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced. All features must have unit tests before implementation.

### IV. In-Memory Storage
The application uses in-memory storage only, with no persistent data storage. All data is lost when the application terminates. This simplifies the initial implementation while maintaining functionality.

### V. Type Safety
All Python code must use type hints for all function parameters and return values. This ensures code clarity, reduces bugs, and improves maintainability.

### VI. Minimal Dependencies
The application should have minimal external dependencies. Only essential libraries should be included to keep the project lightweight and reduce potential security vulnerabilities.

## Additional Constraints

Technology Stack:
- Python 3.13+ required
- UV for dependency management (optional, but preferred)
- Console-based interface (simple text menu or command style)
- In-memory storage only (list of dicts or dataclass)

Project Structure:
- src/todo_app/
  - __init__.py
  - models.py (Task dataclass)
  - storage.py (InMemoryStorage)
  - cli.py (Command line interface)
  - main.py (Entry point)
- README.md with setup and run instructions
- requirements.txt for dependencies

## Development Workflow

Code Review Requirements:
- All pull requests must be reviewed before merging
- Code must pass all tests before merging
- New features must include appropriate tests
- Code must follow PEP 8 style guidelines

Quality Gates:
- 100% test coverage for critical functionality
- All tests must pass in CI environment
- Code must be properly documented with docstrings

## Governance

This constitution supersedes all other practices. All development must comply with these principles. Amendments require documentation, approval, and migration plan if needed.

**Version**: 1.0.0 | **Ratified**: 2025-01-01 | **Last Amended**: 2025-12-28
