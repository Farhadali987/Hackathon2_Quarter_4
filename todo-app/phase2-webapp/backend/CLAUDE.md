# Backend Guide for Todo App Phase II

This guide provides specific instructions and context for working on the backend of the Todo App Phase II project.

## Tech Stack

- **Runtime**: Node.js
- **Framework**: Next.js API Routes
- **Authentication**: Better Auth
- **ORM**: Prisma
- **Database**: Neon Postgres
- **Language**: TypeScript

## Directory Structure

```
backend/
├── prisma/
│   ├── schema.prisma       # Database schema
│   └── migrations/         # Database migration files
├── src/
│   ├── models/            # Data models (if needed beyond Prisma)
│   ├── services/          # Business logic and data operations
│   ├── middleware/        # Authentication and other middleware
│   └── api/               # API route handlers
├── package.json           # Backend dependencies
└── tsconfig.json          # TypeScript configuration
```

## Key Implementation Patterns

### Authentication
- Use Better Auth for user registration/login
- Implement JWT verification middleware for protected routes
- Extract user ID from JWT payload for data isolation
- Return appropriate HTTP status codes for auth errors

### Database Operations
- Use Prisma ORM for all database operations
- Implement proper error handling for database operations
- Use transactions for complex operations
- Implement proper data validation before database operations

### API Routes
- Follow RESTful conventions
- Implement proper HTTP status codes
- Include comprehensive error handling
- Validate input data before processing
- Implement rate limiting where appropriate

### Data Isolation
- Always filter queries by the authenticated user's ID
- Verify that users can only modify their own data
- Implement proper authorization checks

## Common Tasks

When implementing backend features:

1. Define data models in the Prisma schema
2. Create service functions for business logic
3. Implement API routes with proper error handling
4. Add authentication/authorization checks
5. Write comprehensive tests for new functionality
6. Follow security best practices
7. Implement proper logging
8. Add input validation

## Security Considerations

- Validate all input data
- Implement proper authentication and authorization
- Use parameterized queries to prevent injection attacks
- Implement rate limiting to prevent abuse
- Log security-relevant events
- Never expose sensitive data in error messages
- Use HTTPS in production