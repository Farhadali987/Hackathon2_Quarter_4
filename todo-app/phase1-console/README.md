# Todo App

A command-line Todo application in Python that stores tasks in memory.

## Features

1. Add a new task (with title and description)
2. List all tasks (with ID, title, description, status: pending/completed)
3. Update a task by ID (title or description)
4. Delete a task by ID
5. Mark a task as complete or incomplete by ID

## Setup

1. Ensure you have Python 3.13+ installed
2. Install dependencies: `pip install -r requirements.txt`

## Usage

Run the application with:
```
python -m src.todo_app.main [command] [arguments]
```

### Commands

- `add "title" "description"` - Add a new task
- `list` - List all tasks
- `update id "new title" "new description"` - Update a task
- `delete id` - Delete a task
- `mark id status` - Mark a task as complete/incomplete

### Examples

```
python -m src.todo_app.main add "Buy groceries" "Milk, eggs, bread"
python -m src.todo_app.main list
python -m src.todo_app.main update 1 "Buy groceries and cook dinner" "Milk, eggs, bread, chicken"
python -m src.todo_app.main delete 1
python -m src.todo_app.main mark 1 completed
```