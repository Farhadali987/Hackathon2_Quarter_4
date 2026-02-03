# Architecture: Monorepo Structure with JWT Authentication Flow

## Monorepo Structure

The application follows a monorepo architecture with clear separation between frontend and backend components:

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

## Frontend-Backend Separation

### Frontend (Next.js)
- Responsible for user interface and user experience
- Makes API calls to backend services
- Manages client-side state and routing
- Implements authentication flow using Better Auth React hooks
- Handles form validation and user interactions

### Backend (Next.js API Routes)
- Provides RESTful API endpoints
- Manages authentication using Better Auth
- Interacts with the database using Prisma ORM
- Implements business logic and data validation
- Ensures user data isolation

## JWT Authentication Flow

The application implements a secure JWT-based authentication system:

1. User submits credentials (email/password) to the authentication endpoint
2. Server validates credentials against the database
3. If valid, server generates a JWT containing user identity information
4. JWT is signed using a shared secret and returned to the client
5. Client stores JWT (typically in memory or secure cookie)
6. For subsequent requests, client includes JWT in Authorization header
7. Server verifies JWT signature and extracts user information
8. Server authorizes the request based on user permissions
9. If JWT expires, client refreshes token or prompts re-authentication

```
Client Request -> Auth Verification -> Business Logic -> Response
     |                |                   |              |
     v                v                   v              v
[JWT in Header] -> [Valid Signature?] -> [User Data] -> [API Result]
```

## Technology Stack

### Frontend Technologies
- Next.js 14+ with App Router
- React 18+
- TypeScript
- Tailwind CSS
- Better Auth (client-side)
- Shadcn/ui components

### Backend Technologies
- Next.js API Routes
- Better Auth (server-side)
- Prisma ORM
- Neon Postgres Database
- TypeScript

## Data Flow

1. User interacts with the frontend UI
2. Frontend sends HTTP requests to API endpoints
3. Backend processes requests, validates data, and performs operations
4. Backend queries/modifies database via Prisma
5. Backend returns JSON responses to frontend
6. Frontend updates UI based on response

## Security Considerations

- All API endpoints require authentication except public routes
- JWTs are signed with a strong secret key
- User data is isolated by user ID in database queries
- Input validation occurs at both frontend and backend layers
- HTTPS is enforced in production