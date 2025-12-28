# Todo Application Frontend - Phase II

This is the frontend component of Phase II of the Evolution of Todo Application project. It implements a full-stack web application with Next.js frontend and FastAPI backend, with Neon PostgreSQL database and JWT-based authentication.

## Features

- Responsive UI with Tailwind CSS
- User authentication (login/register)
- Todo management (CRUD operations)
- Priority and due date management
- Todo filtering and search
- Clean, modern user interface
- Ready for AI integration (Phase III)

## Requirements

- Node.js 18+
- npm or yarn

## Installation

1. Clone or download this repository
2. Navigate to the `todo-app/phase2-webapp/frontend` directory
3. Install dependencies:
   ```bash
   npm install
   # or
   yarn install
   ```

## Configuration

The application uses environment variables for configuration. You can set them in a `.env.local` file:

```bash
NEXT_PUBLIC_BACKEND_API_URL=http://localhost:8000/api/v1
```

## Usage

Start the development server:
```bash
npm run dev
# or
yarn dev
```

The app will be available at http://localhost:3000

## Build for Production

Create an optimized production build:
```bash
npm run build
```

Then start the production server:
```bash
npm start
```

## Project Structure

```
frontend/
├── pages/                  # Next.js pages
│   ├── index.js           # Dashboard/home page
│   ├── login.js           # Login page
│   ├── register.js        # Registration page
│   ├── todos.js           # Todo management page
│   └── _app.js            # App component wrapper
├── components/            # Reusable React components
│   └── Layout.js          # Main layout component
├── contexts/              # React contexts
│   └── AuthContext.js     # Authentication context
├── services/              # API service functions
│   └── api.js             # API client and endpoints
├── styles/                # Global styles
│   └── globals.css        # Global CSS and Tailwind imports
├── public/                # Static assets (images, etc.)
├── package.json           # Dependencies and scripts
├── next.config.js         # Next.js configuration
├── tailwind.config.js     # Tailwind CSS configuration
└── README.md              # This file
```

## Pages

- `/` - Dashboard with todo overview
- `/login` - User login page
- `/register` - User registration page
- `/todos` - Todo management page
- `/completed` - Completed todos (to be implemented)
- `/ai` - AI assistant (Phase III)

## API Integration

The frontend communicates with the backend API through `services/api.js`, which includes:
- Authentication requests (login, register, profile)
- Todo operations (create, read, update, delete, search)
- AI endpoints (for Phase III)

## State Management

- Authentication state is managed through React Context API
- Local storage is used to persist authentication tokens
- Component state is managed with React hooks (useState, useEffect, etc.)

## Next Phase

In Phase III, this frontend will be enhanced with:
- AI-powered natural language processing interface
- Voice command integration
- Multilingual support (Urdu)
- Advanced AI suggestions and insights