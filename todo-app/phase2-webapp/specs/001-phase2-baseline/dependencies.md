# Phase II Dependencies for Todo App

## Frontend Dependencies

### Core Framework
- **Next.js** (v14.x): React-based framework for building the web application
- **React** (v18.x): UI library for building user interfaces
- **TypeScript** (v5.x): Type-safe superset of JavaScript

### Styling
- **Tailwind CSS** (v3.x): Utility-first CSS framework
- **shadcn/ui**: Pre-built accessible UI components that integrate with Tailwind
- **clsx**: Utility for conditionally joining CSS class names
- **tailwind-merge**: Utility for merging Tailwind CSS classes with conflicts

### State Management
- **React Hooks**: Built-in React functionality for state management
- **Zustand** (optional): Lightweight state management solution if needed beyond React Hooks

### Authentication
- **Better Auth**: Authentication library for handling user registration and login
- **JWT Decode**: Library for decoding JWT tokens on the frontend

### HTTP Client
- **Axios** or **fetch**: For making API requests to backend endpoints

### Forms
- **React Hook Form**: For form handling and validation
- **Zod**: For schema validation

### Icons
- **Lucide React**: Icon library with consistent design

### Development Tools
- **ESLint**: JavaScript linter for code quality
- **Prettier**: Code formatter for consistent code style
- **@types/node**: TypeScript definitions for Node.js
- **@types/react**: TypeScript definitions for React
- **@types/react-dom**: TypeScript definitions for React DOM

## Backend Dependencies

### Runtime & Framework
- **Node.js** (v18+): JavaScript runtime environment
- **Next.js API Routes**: Server-side API endpoints within the Next.js framework

### Authentication
- **Better Auth**: Authentication library for handling user registration and login
- **JWT**: JSON Web Token implementation for session management

### Database & ORM
- **Neon Postgres**: Cloud PostgreSQL database provider
- **Prisma**: Modern database toolkit and ORM
- **@prisma/client**: Prisma client for database access
- **postgresql**: PostgreSQL driver for Prisma

### Validation
- **Zod**: Schema validation library

### Security
- **bcryptjs**: Password hashing library
- **helmet**: Security middleware for Express.js (if needed)
- **cors**: Cross-origin resource sharing middleware

### Environment Variables
- **dotenv**: Environment variable management

### Development Tools
- **prisma**: Prisma CLI for database operations
- **@types/bcryptjs**: TypeScript definitions for bcryptjs

## Testing Dependencies

### Unit/Integration Testing
- **Jest**: JavaScript testing framework
- **React Testing Library**: Testing utilities for React components
- **@testing-library/jest-dom**: Custom Jest matchers for DOM elements
- **@testing-library/react**: React-specific testing utilities

### End-to-End Testing
- **Playwright**: End-to-end testing framework
- **@playwright/test**: Playwright testing library

## Build & Deployment Dependencies

### Package Management
- **npm** or **pnpm**: Package managers

### Linting & Formatting
- **ESLint**: JavaScript linter
- **eslint-config-next**: ESLint configuration for Next.js
- **Prettier**: Code formatter
- **prettier-plugin-tailwindcss**: Prettier plugin for Tailwind CSS

### Build Tools
- **Next.js Build**: Built-in build system

## DevOps Dependencies

### Monitoring & Logging
- **Winston** (optional): Logging library
- **Next.js Built-in Logging**: For basic logging needs

### Performance
- **@next/env**: For environment-specific configurations

## Optional Dependencies

### Analytics
- **Plausible** or **Google Analytics**: For tracking user behavior (if needed)

### Error Tracking
- **Sentry** (optional): Error tracking and monitoring

## Version Ranges

### Frontend
- Next.js: ^14.0.0
- React: ^18.2.0
- TypeScript: ^5.0.0
- Tailwind CSS: ^3.3.0
- shadcn/ui: ^0.8.0

### Backend
- Node.js: ^18.0.0
- Prisma: ^5.0.0
- Better Auth: ^0.2.0

### Testing
- Jest: ^29.0.0
- Playwright: ^1.30.0