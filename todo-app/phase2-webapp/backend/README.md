# Todo Application Backend - Phase II

This is the backend component of Phase II of the Evolution of Todo Application project. It implements a full-stack web application with Next.js frontend and FastAPI backend, with Neon PostgreSQL database and JWT-based authentication.

## Features

- Complete REST API for todo management
- User authentication with JWT tokens
- Todo CRUD operations with filtering and search
- Priority and due date management
- Tagging system for todos
- API documentation via Swagger UI
- Database models with SQLModel/PostgreSQL
- Ready for AI integration (Phase III)

## Requirements

- Python 3.8+
- PostgreSQL (or Neon PostgreSQL connection)
- Redis (for caching, optional)

## Installation

1. Clone or download this repository
2. Navigate to the `todo-app/phase2-webapp/backend` directory
3. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Set up environment variables:
   - Copy `.env.example` to `.env`
   - Update the database connection string and other settings as needed
   - Generate a secure `SECRET_KEY` for JWT tokens

## Configuration

The application uses environment variables for configuration. Key settings include:

- `DATABASE_URL`: PostgreSQL connection string
- `SECRET_KEY`: Secret key for JWT token signing
- `ALGORITHM`: JWT algorithm (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token expiration time
- `REDIS_URL`: Redis connection string (optional, for caching)

## Usage

Start the development server:
```bash
cd src
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at:
- Swagger UI: http://localhost:8000/docs
- API endpoint: http://localhost:8000/api/v1

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register a new user
- `POST /api/v1/auth/login` - Login and get JWT tokens
- `POST /api/v1/auth/logout` - Logout (placeholder)
- `GET /api/v1/auth/profile` - Get user profile
- `PUT /api/v1/auth/profile` - Update user profile

### Todos
- `GET /api/v1/todos` - List todos with filters
- `POST /api/v1/todos` - Create a new todo
- `GET /api/v1/todos/{id}` - Get a specific todo
- `PUT /api/v1/todos/{id}` - Update a todo
- `PATCH /api/v1/todos/{id}/complete` - Mark todo as complete/incomplete
- `DELETE /api/v1/todos/{id}` - Delete a todo
- `GET /api/v1/todos/search` - Search todos

### AI Endpoints (Placeholders for Phase III)
- `POST /api/v1/ai/todos` - Process natural language commands
- `GET /api/v1/ai/suggestions` - Get AI-powered suggestions
- `POST /api/v1/ai/voice` - Process voice commands

## Project Structure

```
backend/
├── src/
│   ├── main.py           # FastAPI application entry point
│   ├── models.py         # SQLModel database models
│   ├── schemas.py        # Pydantic request/response models
│   ├── auth.py           # Authentication and security utilities
│   ├── database.py       # Database utilities and session management
│   ├── services.py       # Business logic services
│   ├── routes.py         # API route definitions
│   └── config.py         # Application configuration
├── requirements.txt      # Python dependencies
├── .env                 # Environment variables
└── README.md            # This file
```

## Database Schema

The application uses SQLModel to define the following tables:

- `users`: User accounts with email, password hash, and profile info
- `todos`: Todo items with title, description, status, priority, due date, etc.
- `todo_tags`: Junction table for many-to-many relationship between todos and tags

## Security

- JWT-based authentication
- Passwords hashed with bcrypt
- Input validation through Pydantic schemas
- SQL injection prevention through ORM

## Testing

Unit tests are included in the `src/test_todo_app.py` file. Run them with:
```bash
python -m pytest src/ -v
```

## Next Phase

In Phase III, this backend will be enhanced with:
- AI-powered natural language processing
- Integration with OpenAI agents
- MCP (Model Context Protocol) implementation
- Multilingual support (Urdu)
