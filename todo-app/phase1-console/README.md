# Phase I: Console-Based Todo Application

## Overview

This is the first phase of the Evolution of Todo project - a simple console-based todo application built with Python. This application provides basic CRUD operations for task management with in-memory storage.

## Features

- Add new tasks with title and description
- List all tasks with their status
- Update existing tasks
- Delete tasks
- Mark tasks as complete/incomplete
- Simple command-line interface

## Prerequisites

- Python 3.13 or higher
- pip (Python package installer)

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/panaversity/hackathon-evolution-of-todo.git
   cd hackathon-evolution-of-todo/todo-app/phase1-console
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Adding a Task
```bash
python -m src.todo_app.main add "Task Title" "Task Description"
```

### Listing All Tasks
```bash
python -m src.todo_app.main list
```

### Updating a Task
```bash
python -m src.todo_app.main update 1 "New Title" "New Description"
```

### Deleting a Task
```bash
python -m src.todo_app.main delete 1
```

### Marking a Task as Complete/Incomplete
```bash
python -m src.todo_app.main mark 1 completed
python -m src.todo_app.main mark 1 incomplete
```

### Getting Help
```bash
python -m src.todo_app.main --help
python -m src.todo_app.main add --help
```

## Architecture

The application follows a clean architecture pattern with clear separation of concerns:

- `models.py`: Defines the Task dataclass
- `storage.py`: Implements in-memory storage with CRUD operations
- `cli.py`: Handles command-line interface and user interaction
- `main.py`: Entry point that parses arguments and routes commands

## Running Tests

To run the unit tests:
```bash
pytest tests/
```

To run tests with coverage:
```bash
pytest tests/ --cov=src.todo_app --cov-report=html
```

## Data Model

The application uses a simple Task model with the following attributes:
- `id`: Unique identifier (integer)
- `title`: Task title (string, required)
- `description`: Task description (string, optional)
- `completed`: Completion status (boolean, default: False)

## Error Handling

The application provides user-friendly error messages for:
- Empty task titles
- Invalid task IDs
- Invalid status values
- Missing arguments

## Future Enhancements

This console application serves as the foundation for future phases:
- Phase II: Web application with persistent storage
- Phase III: AI-powered chatbot interface
- Phase IV: Containerized deployment
- Phase V: Cloud-native event-driven architecture

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Run the test suite
6. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.