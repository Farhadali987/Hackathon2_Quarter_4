# MCP Server - Phase III Todo AI Chatbot

MCP server providing stateless tools for task management operations.

## Setup

### Prerequisites
- Python 3.11+
- PostgreSQL (Neon PostgreSQL recommended)

### Installation

1. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment:
```bash
cp .env.example .env
# Edit .env with your configuration
```

### Running

Development mode:
```bash
python mcp_server.py
```

Server starts on http://localhost:8001

### Testing

Run all tests:
```bash
pytest tests/ -v
```

Run with coverage:
```bash
pytest tests/ -v --cov=. --cov-report=html
```

## Project Structure

```
mcp/
├── mcp_server.py            # MCP server initialization
├── tools/
│   ├── add_task.py          # Add task tool
│   ├── list_tasks.py        # List tasks tool
│   ├── complete_task.py     # Complete task tool
│   ├── delete_task.py       # Delete task tool
│   └── update_task.py       # Update task tool
├── tests/
│   └── test_tools.py        # Tool tests
├── requirements.txt         # Dependencies
└── README.md                # This file
```

## MCP Tools

### add_task
Creates a new task with title, description, priority, due date, and tags.

### list_tasks
Retrieves tasks with optional filters (status, priority, date range).

### complete_task
Marks a task as complete or incomplete.

### delete_task
Deletes a task permanently.

### update_task
Updates task fields (title, description, priority, due date, tags).

## Architecture

- **Stateless Design**: No internal state between calls
- **User Isolation**: All operations filtered by user_id
- **Structured Responses**: Consistent JSON format
- **Error Handling**: Graceful error responses

## Environment Variables

See `.env.example` for all required configuration.

Key variables:
- `DATABASE_URL`: PostgreSQL connection string
- `MCP_SERVER_PORT`: Server port (default: 8001)

## Development

### Adding New Tools

1. Create tool file in `tools/`
2. Implement tool function with type hints
3. Register tool in `mcp_server.py`
4. Add tests in `tests/`

### Tool Pattern

```python
@mcp_tool
def tool_name(user_id: UUID, param: str) -> Dict[str, Any]:
    # Validate inputs
    # Perform database operation
    # Return structured response
    return {
        "status": "success",
        "message": "Operation completed",
        "data": {}
    }
```

## Troubleshooting

See `docs/troubleshooting.md` for common issues and solutions.
