# Phase II: Full-Stack Web Application

## Overview

Phase II of the Evolution of Todo project implements a full-stack web application with Next.js frontend and FastAPI backend. This phase introduces user authentication, persistent storage with Neon PostgreSQL, and a responsive UI for task management.

## Features

- **User Authentication**: Secure registration and login with JWT tokens
- **Task Management**: Full CRUD operations for tasks with priority, due dates, and tags
- **Project Management**: Organize tasks into projects
- **Responsive UI**: Works on desktop and mobile devices
- **Search & Filter**: Find tasks by keyword, status, priority, etc.
- **Sorting**: Sort tasks by various criteria (date, priority, title)

## Tech Stack

- **Frontend**: Next.js 16+, React, TypeScript
- **Backend**: FastAPI, Python 3.13+
- **Database**: Neon Serverless PostgreSQL
- **Authentication**: Better Auth with JWT
- **ORM**: SQLModel for database modeling
- **Styling**: Tailwind CSS

## Architecture

```
frontend/
├── pages/          # Next.js pages
├── components/     # Reusable React components
├── services/       # API service functions
├── hooks/          # Custom React hooks
└── styles/         # Global styles
backend/
├── src/
│   ├── models/     # SQLModel database models
│   ├── services/   # Business logic services
│   ├── routes/     # API route definitions
│   ├── auth/       # Authentication utilities
│   └── database/   # Database utilities
└── tests/          # Backend tests
```

## Setup Instructions

### Prerequisites

- Node.js 18+
- Python 3.13+
- pip
- Neon PostgreSQL account

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd todo-app/phase2-webapp/backend
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your Neon PostgreSQL connection string and auth secret
   ```

5. Run database migrations:
   ```bash
   alembic upgrade head
   ```

6. Start the backend server:
   ```bash
   uvicorn src.main:app --reload
   ```

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd todo-app/phase2-webapp/frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your backend API URL
   ```

4. Start the development server:
   ```bash
   npm run dev
   ```

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register a new user
- `POST /api/auth/login` - Login a user
- `GET /api/auth/profile` - Get current user profile
- `PUT /api/auth/profile` - Update user profile

### Tasks
- `GET /api/todos` - List all tasks for the authenticated user
- `POST /api/todos` - Create a new task
- `GET /api/todos/{id}` - Get a specific task
- `PUT /api/todos/{id}` - Update a task
- `PATCH /api/todos/{id}/complete` - Mark a task as complete/incomplete
- `DELETE /api/todos/{id}` - Delete a task

### Projects
- `GET /api/projects` - List all projects for the authenticated user
- `POST /api/projects` - Create a new project
- `GET /api/projects/{id}` - Get a specific project
- `PUT /api/projects/{id}` - Update a project
- `DELETE /api/projects/{id}` - Delete a project

## Environment Variables

### Backend (.env)
- `DATABASE_URL` - Neon PostgreSQL connection string
- `BETTER_AUTH_SECRET` - Secret key for JWT tokens
- `ACCESS_TOKEN_EXPIRE_MINUTES` - Token expiration time

### Frontend (.env)
- `NEXT_PUBLIC_API_URL` - Backend API URL (e.g., http://localhost:8000)

## Running Tests

### Backend Tests
```bash
cd todo-app/phase2-webapp/backend
pytest tests/
```

### Frontend Tests
```bash
cd todo-app/phase2-webapp/frontend
npm test
```

## Docker Deployment

### Building Images
```bash
# Backend
cd todo-app/phase2-webapp/backend
docker build -t todo-backend .

# Frontend
cd todo-app/phase2-webapp/frontend
docker build -t todo-frontend .
```

### Running Containers
```bash
# Backend (requires database)
docker run -d --name todo-backend -p 8000:8000 \
  -e DATABASE_URL="your_database_url" \
  -e BETTER_AUTH_SECRET="your_secret" \
  todo-backend

# Frontend
docker run -d --name todo-frontend -p 3000:3000 \
  -e NEXT_PUBLIC_API_URL="http://localhost:8000" \
  todo-frontend
```

## Deployment

For production deployment, consider:
1. Using environment variables for configuration
2. Setting up SSL certificates
3. Configuring a reverse proxy (nginx)
4. Setting up a process manager (PM2 for Node.js, gunicorn for Python)
5. Implementing proper logging and monitoring

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Commit your changes (`git commit -m 'Add some amazing feature'`)
5. Push to the branch (`git push origin feature/amazing-feature`)
6. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Windows-Specific Instructions

If you encounter issues with symbolic links on Windows (common Next.js error "EINVAL: invalid argument, readlink"), follow these steps:

1. Use the Windows-specific startup script:
   ```bash
   # Double-click start-windows.bat or run in command prompt
   start-windows.bat
   ```

   Or use PowerShell:
   ```powershell
   # Right-click and run with PowerShell
   .\start-windows.ps1
   ```

2. Alternatively, clear the Next.js cache manually before starting:
   ```bash
   cd frontend
   rmdir /s /q .next
   npm run dev
   ```

3. If you still encounter issues, try running the development server with the Windows-specific script:
   ```bash
   cd frontend
   npm run dev:win
   ```

4. Make sure your Next.js configuration includes the Windows-specific settings:
   ```javascript
   const nextConfig = {
     experimental: {
       // Disable symbolic links on Windows to avoid EINVAL errors
       windows: true,
     },
     // ... rest of your config
   };
   ```

These steps should resolve the symbolic link issues commonly encountered when running Next.js on Windows.