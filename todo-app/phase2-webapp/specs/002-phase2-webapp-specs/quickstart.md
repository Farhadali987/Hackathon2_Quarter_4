# Quickstart Guide: Phase II Web Application

## Prerequisites

- Node.js 18+ installed
- npm or yarn package manager
- Neon.tech account for Postgres database
- Better Auth account (or self-hosted instance)

## Setup Instructions

### 1. Clone and Initialize the Repository

```bash
# Clone the repository
git clone <repository-url>
cd hackathon-todo

# Install dependencies
npm install
# OR
yarn install
```

### 2. Environment Configuration

Copy the example environment file and configure your settings:

```bash
cp .env.example .env.local
```

Then update the `.env.local` file with your specific configuration:

```env
# Database
DATABASE_URL="your-neon-postgres-connection-string"

# Authentication
BETTER_AUTH_SECRET="your-super-secret-jwt-key-here"
NEXT_PUBLIC_BASE_URL="http://localhost:3000"

# Better Auth (if self-hosted)
BETTER_AUTH_URL="http://localhost:3000"
```

### 3. Database Setup

Run the database migrations to set up your tables:

```bash
# Navigate to backend directory
cd backend

# Run Prisma migrations
npx prisma migrate dev

# Generate Prisma client
npx prisma generate
```

### 4. Run the Application

Start the development server:

```bash
# From the project root
npm run dev
# OR
yarn dev
```

The application will be available at `http://localhost:3000`.

## Key Features Walkthrough

### Authentication Flow

1. Visit `/register` to create a new account
2. Use your credentials to log in at `/login`
3. Once authenticated, you'll be redirected to the dashboard at `/dashboard`

### Task Management

1. On the dashboard, you can create new tasks using the "New Task" form
2. View, edit, or delete existing tasks
3. Toggle task completion status with the checkbox
4. Filter and sort tasks as needed

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Authenticate user
- `POST /api/auth/logout` - Logout user
- `GET /api/auth/me` - Get current user

### Task Management
- `GET /api/tasks` - Get all user tasks
- `POST /api/tasks` - Create new task
- `GET /api/tasks/:id` - Get specific task
- `PUT /api/tasks/:id` - Update task
- `DELETE /api/tasks/:id` - Delete task
- `PATCH /api/tasks/:id/toggle` - Toggle task completion

## Development Commands

```bash
# Run development server
npm run dev

# Build for production
npm run build

# Run tests
npm run test

# Lint code
npm run lint

# Format code
npm run format
```

## Troubleshooting

### Common Issues

1. **Database Connection Error**: Verify your `DATABASE_URL` in `.env.local` is correct
2. **Authentication Not Working**: Ensure `BETTER_AUTH_SECRET` is set and consistent
3. **API Calls Failing**: Check that your `NEXT_PUBLIC_BASE_URL` is properly configured

### Getting Help

- Check the API documentation at `/api/docs` (if enabled)
- Review the contracts in `specs/002-phase2-webapp-specs/contracts/`
- Examine the data model in `specs/002-phase2-webapp-specs/data-model.md`