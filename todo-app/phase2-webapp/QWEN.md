# Todo App Phase II - Qwen Agent Guide

## Project Overview
This is a full-stack web application for task management with user authentication. It uses Next.js for the frontend, with authentication handled by Better Auth, and Neon Postgres for data storage.

## Project Structure
```
todo-app/
├── frontend/                 # Next.js frontend application
│   ├── public/               # Static assets
│   ├── styles/               # Global styles and Tailwind config
│   ├── components/           # Reusable UI components
│   ├── lib/                  # Shared utilities
│   ├── hooks/                # Custom React hooks
│   ├── services/             # API service functions
│   ├── pages/                # Next.js pages and API routes
│   ├── middleware.js         # Next.js middleware
│   ├── next.config.js        # Next.js configuration
│   ├── tailwind.config.js    # Tailwind CSS configuration
│   └── package.json          # Frontend dependencies
├── backend/                  # Backend-specific files (if needed separately)
│   ├── prisma/               # Prisma schema and migrations
│   └── src/                  # Backend source files
├── specs/                    # Specification files
├── .specify/                 # Spec-Kit Plus configuration
├── .spec-kit/                # Project configuration
├── .env.example              # Example environment variables
├── README.md                 # Project documentation
└── package.json              # Root package.json
```

## Implementation Guide for Qwen

### Frontend Implementation
1. When implementing Next.js pages, use the App Router (app directory) structure
2. For authentication, integrate with Better Auth's React hooks
3. Use Tailwind CSS for styling with shadcn/ui components
4. Implement responsive design using Tailwind's responsive utilities
5. Create API service functions to handle communication with backend endpoints
6. Use TypeScript for type safety throughout the application

### Backend Implementation
1. Use Next.js API routes for backend functionality
2. Implement authentication using Better Auth
3. Use Prisma ORM to interact with Neon Postgres database
4. Create proper validation for all API endpoints
5. Implement JWT-based authentication with proper security measures
6. Ensure user data isolation (users can only access their own data)

### Key Implementation Points
1. **User Authentication**: Implement secure registration, login, and session management
2. **Task Management**: Implement full CRUD operations for tasks
3. **Data Isolation**: Ensure users can only access their own tasks
4. **Security**: Implement proper validation, sanitization, and authentication checks
5. **Responsive UI**: Create a mobile-friendly interface using Tailwind CSS

### Common File Locations
- Frontend pages: `frontend/src/app/`
- Frontend components: `frontend/src/components/`
- API routes: `frontend/src/pages/api/`
- Backend services: `backend/src/services/` (if applicable)
- Database schema: `backend/prisma/schema.prisma`
- Environment config: `.env.local`

## Environment Variables
- `DATABASE_URL`: Connection string for Neon Postgres database
- `BETTER_AUTH_SECRET`: Secret for JWT token signing
- `NEXT_PUBLIC_BASE_URL`: Base URL for the application

## API Endpoints
- Authentication: `/api/auth/[action]` (register, login, logout, me)
- Tasks: `/api/tasks` (GET, POST) and `/api/tasks/[id]` (GET, PUT, DELETE)
- Task toggle: `/api/tasks/[id]/toggle` (PATCH)

## Testing
- Unit tests for components and utility functions
- Integration tests for API endpoints
- End-to-end tests for critical user flows