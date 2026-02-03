# Frontend Guide for Todo App Phase II

This guide provides specific instructions and context for working on the frontend of the Todo App Phase II project.

## Tech Stack

- **Framework**: Next.js 14 with App Router
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **Components**: shadcn/ui components
- **Authentication**: Better Auth React integration

## Directory Structure

```
frontend/
├── public/                 # Static assets
├── styles/                 # Global styles and Tailwind config
├── components/             # Reusable UI components
│   ├── auth/              # Authentication-related components
│   ├── tasks/             # Task management components
│   └── ui/                # Reusable UI primitives
├── lib/                    # Shared utilities and constants
├── hooks/                  # Custom React hooks
├── services/               # API service functions
├── app/                    # Next.js App Router pages
│   ├── api/               # API routes
│   ├── auth/              # Authentication pages
│   └── dashboard/         # Main application pages
├── middleware.ts           # Next.js middleware
├── next.config.js          # Next.js configuration
├── tailwind.config.js      # Tailwind CSS configuration
└── package.json            # Frontend dependencies
```

## Key Implementation Patterns

### Authentication
- Use Better Auth's React hooks (`useSession`, `useSignin`, `useSignout`)
- Protect routes using the `requireAuth` wrapper
- Store session data in React context for global access

### API Communication
- Use the service layer in `services/` for all API calls
- Include JWT tokens in headers for authenticated requests
- Handle loading and error states consistently

### Component Structure
- Create reusable components in the `components/` directory
- Follow the container/presentational pattern
- Use TypeScript interfaces for props and state
- Implement proper accessibility attributes

### Styling
- Use Tailwind CSS utility classes
- Follow the design system defined in `tailwind.config.js`
- Create reusable component classes in the `styles/` directory

## Common Tasks

When implementing frontend features:

1. Create new components in the appropriate subdirectory of `components/`
2. Use TypeScript interfaces to define prop types
3. Implement responsive design using Tailwind's responsive prefixes
4. Add proper loading and error states
5. Follow accessibility best practices
6. Use the existing service layer for API communication
7. Implement proper form validation
8. Follow the existing authentication patterns

## Security Considerations

- Never log sensitive data to the console in production
- Sanitize user inputs before sending to the backend
- Use HTTPS for all API communications
- Store tokens securely (preferably in memory rather than localStorage)