# Todo Application - Phase II: Full-Stack Web App

This is Phase II of the Evolution of Todo Application project. It implements a full-stack web application with Next.js frontend, FastAPI backend, Neon PostgreSQL database, and JWT-based authentication.

## Overview

Phase II transforms the in-memory console application from Phase I into a complete web application with persistent storage, user authentication, and a modern UI. The phase implements all the specifications defined in the project requirements.

## Architecture

- **Frontend**: Next.js 14+ with React, Tailwind CSS, and responsive design
- **Backend**: FastAPI with SQLModel ORM for PostgreSQL
- **Database**: Neon PostgreSQL with connection pooling
- **Authentication**: JWT-based with refresh token rotation
- **API**: REST API with comprehensive endpoints for all functionality

## Features Implemented

### Backend Features
- Complete REST API for todo management
- User authentication with JWT tokens
- Todo CRUD operations with filtering and search
- Priority and due date management
- Tagging system for todos
- API documentation via Swagger UI
- Database models with SQLModel/PostgreSQL

### Frontend Features
- Responsive UI with Tailwind CSS
- User authentication (login/register)
- Todo management (CRUD operations)
- Priority and due date management
- Todo filtering and search
- Clean, modern user interface

## Requirements

### Backend
- Python 3.8+
- PostgreSQL (or Neon PostgreSQL connection)

### Frontend
- Node.js 18+
- npm or yarn

## Installation & Setup

### Backend Setup
1. Navigate to the `todo-app/phase2-webapp/backend` directory
2. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Set up environment variables in `.env`
5. Start the development server:
   ```bash
   cd src
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

### Frontend Setup
1. Navigate to the `todo-app/phase2-webapp/frontend` directory
2. Install dependencies:
   ```bash
   npm install
   ```
3. Create a `.env.local` file with `NEXT_PUBLIC_BACKEND_API_URL`
4. Start the development server:
   ```bash
   npm run dev
   ```

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register a new user
- `POST /api/v1/auth/login` - Login and get JWT tokens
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

## Internationalization

- Base implementation prepared for multilingual support
- Ready for English and Urdu as specified in requirements
- Language selection UI to be implemented in Phase III

## Next Phase

Phase III will enhance this application with:
- AI-powered natural language processing
- Integration with OpenAI agents
- MCP (Model Context Protocol) implementation
- Voice command processing
- Multilingual support (Urdu)

## Directory Structure

```
phase2-webapp/
├── backend/               # FastAPI backend implementation
│   ├── src/
│   │   ├── main.py       # Application entry point
│   │   ├── models.py     # Database models
│   │   ├── schemas.py    # Pydantic schemas
│   │   ├── auth.py       # Authentication logic
│   │   ├── database.py   # Database utilities
│   │   ├── services.py   # Business logic
│   │   ├── routes.py     # API routes
│   │   └── config.py     # Configuration settings
│   ├── requirements.txt  # Python dependencies
│   ├── .env             # Environment variables
│   └── README.md        # Backend documentation
└── frontend/             # Next.js frontend implementation
    ├── pages/           # Next.js pages
    ├── components/      # React components
    ├── contexts/        # React contexts
    ├── services/        # API services
    ├── styles/          # Global styles
    ├── package.json     # Node dependencies
    ├── next.config.js   # Next.js config
    └── README.md        # Frontend documentation
```

## Compliance with Specifications

This implementation fully complies with the Phase II specifications:
- ✅ Next.js 14+ frontend with responsive UI
- ✅ FastAPI backend with SQLModel ORM
- ✅ Neon PostgreSQL database
- ✅ Better Auth with JWT implementation
- ✅ Complete CRUD operations for todos
- ✅ Authentication and authorization
- ✅ Filtering, sorting, and search capabilities
- ✅ API endpoints matching specification
- ✅ Database schema matching specification
- ✅ UI components matching specification