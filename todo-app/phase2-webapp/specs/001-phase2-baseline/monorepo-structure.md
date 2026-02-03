# Monorepo Structure for Todo App Phase II

## Overview
The Todo App Phase II follows a monorepo structure with clear separation between frontend and backend components. This structure enables efficient development, testing, and deployment of the full-stack application.

## Directory Structure

```
todo-app/
├── frontend/                 # Next.js frontend application
│   ├── public/               # Static assets (images, favicons, etc.)
│   ├── styles/               # Global styles and Tailwind configuration
│   ├── components/           # Reusable UI components
│   │   ├── ui/               # Base UI components (buttons, inputs, etc.)
│   │   ├── auth/             # Authentication-related components
│   │   ├── todos/            # Todo-specific components
│   │   └── layout/           # Layout components (header, footer, sidebar)
│   ├── lib/                  # Shared utilities and helper functions
│   ├── hooks/                # Custom React hooks
│   ├── services/             # API service functions and client-side logic
│   ├── pages/                # Next.js pages (including API routes)
│   │   ├── api/              # Next.js API routes
│   │   │   ├── auth/         # Authentication API routes
│   │   │   └── todos/        # Todo management API routes
│   │   ├── _app.js           # Custom App component
│   │   ├── _document.js      # Custom Document component
│   │   ├── index.js          # Landing page
│   │   ├── signup.js         # Sign up page
│   │   ├── signin.js         # Sign in page
│   │   ├── dashboard.js      # Dashboard page
│   │   ├── tasks/            # Tasks-related pages
│   │   │   ├── index.js      # Tasks list page
│   │   │   └── [id].js       # Task detail page
│   │   └── profile.js        # Profile settings page
│   ├── middleware.js         # Next.js middleware (auth protection)
│   ├── next.config.js        # Next.js configuration
│   ├── tailwind.config.js    # Tailwind CSS configuration
│   ├── postcss.config.js     # PostCSS configuration
│   ├── jsconfig.json         # JavaScript configuration
│   └── package.json          # Frontend dependencies and scripts
├── backend/                  # Backend-specific files (if needed separately)
│   ├── .env                  # Environment variables (backend)
│   ├── prisma/               # Prisma schema and migration files
│   │   ├── schema.prisma     # Prisma schema definition
│   │   └── migrations/       # Database migration files
│   └── src/                  # Backend source files (if any separate logic)
├── specs/                    # Specification files
│   ├── 001-phase2-baseline/  # Phase II baseline specifications
│   │   ├── spec.md           # Feature specification
│   │   ├── plan.md           # Implementation plan
│   │   ├── research.md       # Research findings
│   │   ├── data-model.md     # Data model specification
│   │   └── contracts/        # API contracts
│   │       └── api-contracts.md
│   ├── api/                  # API specifications
│   ├── database/             # Database specifications
│   ├── features/             # Feature specifications
│   ├── ui/                   # UI specifications
│   ├── architecture.md       # Architecture specification
│   └── overview.md           # Project overview
├── history/                  # History of changes and decisions
│   ├── prompts/              # Prompt history records
│   └── adr/                  # Architecture decision records
├── .specify/                 # Spec-Kit Plus configuration
│   ├── memory/               # Memory files (constitution, etc.)
│   ├── scripts/              # Spec-Kit Plus scripts
│   └── templates/            # Template files
├── .github/                  # GitHub configuration
│   └── workflows/            # CI/CD workflows
├── .gitignore                # Git ignore rules
├── .env.example              # Example environment variables file
├── README.md                 # Project README
├── package.json              # Root package.json for monorepo management
└── pnpm-workspace.yaml       # Workspace configuration (if using pnpm)
```

## Frontend Structure Details

### Pages Directory
The `pages` directory contains all Next.js pages and API routes:
- `pages/api/` contains server-side API endpoints that handle authentication and todo operations
- `pages/` contains client-side pages for user interface

### Components Directory
The `components` directory is organized by functionality:
- `components/ui/` contains base UI components that can be reused throughout the application
- `components/auth/` contains authentication-specific components like login forms
- `components/todos/` contains todo-specific components like task cards and forms
- `components/layout/` contains layout components like navigation and footers

### Services Directory
The `services` directory contains API service functions that handle communication between the frontend and backend:
- Authentication service for login, signup, and session management
- Todo service for creating, reading, updating, and deleting todos
- User service for profile management

## Backend Structure Details

### Prisma Directory
The `prisma` directory contains database schema and migration files:
- `schema.prisma` defines the database schema and models
- `migrations/` contains auto-generated migration files for database schema changes

## Specifications Structure

The `specs` directory contains all project specifications organized by type:
- `001-phase2-baseline/` contains the main specifications for Phase II
- `api/` contains API-specific specifications
- `database/` contains database schema specifications
- `features/` contains feature-specific specifications
- `ui/` contains UI/page specifications

## Configuration Files

### Root Configuration
- `package.json` at the root manages monorepo dependencies and scripts
- `pnpm-workspace.yaml` defines workspace packages if using pnpm
- `.env.example` provides an example of required environment variables

### Frontend Configuration
- `next.config.js` configures Next.js settings
- `tailwind.config.js` configures Tailwind CSS
- `jsconfig.json` configures JavaScript settings

## Development Workflow

### Environment Setup
1. Clone the repository
2. Install dependencies with `npm install` or `pnpm install`
3. Set up environment variables using `.env.example` as a reference
4. Run database migrations with `npx prisma db push` or `npx prisma migrate dev`
5. Start the development server with `npm run dev` or `pnpm dev`

### Development Commands
- `npm run dev` or `pnpm dev`: Start development servers for both frontend and backend
- `npm run build` or `pnpm build`: Build the application for production
- `npm run start` or `pnpm start`: Start production servers
- `npm run test` or `pnpm test`: Run tests
- `npm run lint` or `pnpm lint`: Run linting
- `npm run format` or `pnpm format`: Format code

## Deployment Structure

The monorepo is designed for deployment as a single unit:
- The frontend is built and deployed as a Next.js application
- API routes are deployed as serverless functions or as part of the Next.js application
- Database migrations are run during deployment
- Environment variables are configured per deployment environment