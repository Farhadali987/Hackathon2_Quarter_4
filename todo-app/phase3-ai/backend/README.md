# Backend - Phase III Todo AI Chatbot

FastAPI backend for AI-powered todo chatbot with OpenAI Agents SDK and MCP tools.

## Setup

### Prerequisites
- Python 3.11+
- PostgreSQL (Neon PostgreSQL recommended)
- OpenAI API key
- Better Auth configuration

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

4. Run database migrations:
```bash
alembic upgrade head
```

### Running

Development mode:
```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

Production mode:
```bash
uvicorn src.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### API Documentation

Once running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Testing

Run all tests:
```bash
pytest tests/ -v
```

Run with coverage:
```bash
pytest tests/ -v --cov=src --cov-report=html
```

## Project Structure

```
backend/
├── src/
│   ├── main.py              # FastAPI application entry point
│   ├── config.py            # Configuration management
│   ├── database.py          # Database connection
│   ├── models.py            # SQLAlchemy models
│   ├── schemas.py           # Pydantic schemas
│   ├── auth.py              # JWT authentication
│   ├── routes.py            # API endpoints
│   ├── services.py          # Business logic
│   ├── agents/
│   │   └── todo_agent.py    # OpenAI Agents SDK integration
│   └── tools/
│       └── mcp_tools.py     # MCP tool implementations
├── tests/
│   ├── unit/                # Unit tests
│   ├── integration/         # Integration tests
│   └── contract/            # Contract tests
├── alembic/                 # Database migrations
├── requirements.txt         # Python dependencies
└── README.md                # This file
```

## Architecture

- **Stateless Design**: No server-side session storage
- **Database-Backed State**: All conversation history in PostgreSQL
- **JWT Authentication**: Better Auth for user isolation
- **MCP Tools**: Standardized tools for task management
- **OpenAI Agents SDK**: Natural language processing

## Environment Variables

See `.env.example` for all required configuration.

Key variables:
- `DATABASE_URL`: PostgreSQL connection string
- `OPENAI_API_KEY`: OpenAI API key
- `BETTER_AUTH_SECRET`: JWT secret key
- `MCP_SERVER_URL`: MCP server endpoint

## Development

### Adding New Endpoints

1. Define Pydantic schemas in `src/schemas.py`
2. Add route handler in `src/routes.py`
3. Implement business logic in `src/services.py`
4. Add tests in `tests/integration/`

### Database Migrations

Create new migration:
```bash
alembic revision --autogenerate -m "Description"
```

Apply migrations:
```bash
alembic upgrade head
```

Rollback:
```bash
alembic downgrade -1
```

## Troubleshooting

See `docs/troubleshooting.md` for common issues and solutions.
