# Todo App Phase II - Claude Guide

This guide provides specific instructions and context for Claude when working on the Todo App Phase II project.

## Project Overview

The Todo App Phase II is a full-stack web application that transforms the console-based todo application into a multi-user web application with authentication. It uses Next.js for the frontend, Better Auth for authentication, and Neon Postgres for data storage.

## Tech Stack

- **Frontend**: Next.js 14, React 18, TypeScript, Tailwind CSS
- **Authentication**: Better Auth
- **Backend**: Next.js API Routes
- **Database**: Neon Postgres with Prisma ORM
- **Styling**: Tailwind CSS with shadcn/ui components

## Key Files and Directories

- `frontend/` - Next.js frontend application
- `backend/` - Backend-specific files (API routes, services)
- `specs/` - Specification files for all features
- `package.json` - Root package configuration
- `.env.local` - Environment variables (not committed)

## Important Implementation Notes

1. **Authentication Flow**: The app uses Better Auth for user registration/login. JWTs are issued upon successful authentication and must be included in requests to protected endpoints.

2. **User Data Isolation**: All task operations must be filtered by the authenticated user's ID to ensure users can only access their own tasks.

3. **API Structure**: API routes are implemented using Next.js API routes in the `frontend/pages/api` directory. Authentication middleware verifies JWTs and extracts user information.

4. **Database Schema**: The Prisma schema defines the User (managed by Better Auth) and Task entities with appropriate relationships and indexes.

## Common Tasks

When implementing features:

1. Always verify authentication for protected routes
2. Ensure user data isolation in database queries
3. Follow the component structure in `frontend/components`
4. Use the service layer in `frontend/services` for API calls
5. Follow the existing patterns for error handling and loading states

## Security Considerations

- Never expose the `BETTER_AUTH_SECRET` in client-side code
- Always validate user permissions before performing operations
- Sanitize user inputs before database operations
- Use HTTPS in production environments