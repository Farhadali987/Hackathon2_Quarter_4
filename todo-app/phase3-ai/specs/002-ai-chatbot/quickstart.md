# Quickstart: AI-Powered Todo Chatbot

## Prerequisites

- Python 3.11+
- pip package manager
- Access to OpenAI API
- Access to Neon Postgres database
- Access to Better Auth service

## Setup Instructions

### 1. Environment Configuration

Create a `.env` file in the backend directory with the following variables:

```env
OPENAI_API_KEY=your_openai_api_key
DATABASE_URL=postgresql://username:password@neon_db_url
BETTER_AUTH_SECRET=your_better_auth_secret
BETTER_AUTH_URL=your_better_auth_url
FRONTEND_URL=http://localhost:3000  # or your frontend URL
```

### 2. Install Dependencies

Navigate to the backend directory and install the required packages:

```bash
cd backend
pip install -r requirements.txt
```

### 3. Database Setup

Run the database migrations to create the necessary tables:

```bash
# From the backend directory
python -m alembic upgrade head
```

This will create the `conversations` and `messages` tables in addition to the existing `tasks` table.

### 4. Start the Backend Server

From the backend directory, start the server:

```bash
uvicorn src.main:app --reload --port 8000
```

The API will be available at `http://localhost:8000`.

### 5. Frontend Configuration

#### ChatKit Setup

1. In your frontend, initialize the ChatKit component:

```javascript
import { OpenAIProvider } from "@ai-sdk/openai";
import { experimental_useObject as useObject } from "ai/react";

// Configure your backend API endpoint
const BACKEND_API_URL = "http://localhost:8000/api";
```

2. Configure domain allowlisting for development:

For local development, you typically don't need domain allowlisting, but for production:

- Go to your OpenAI dashboard
- Navigate to the ChatKit configuration
- Add your domain to the allowed domains list

### 6. Testing the Setup

1. Start the backend server (step 4)
2. Start your frontend application
3. Log in with valid credentials
4. Send a test message like "Add buy milk to my tasks"
5. Verify that the task is created in your task list

## Common Issues and Solutions

### Authentication Issues

- Ensure your JWT token is valid and not expired
- Check that the `Authorization` header is properly set in requests
- Verify that the `user_id` in the token matches the requested user_id in the API

### Database Connection Issues

- Verify that your `DATABASE_URL` is correct
- Ensure that your database allows connections from your application
- Check that the required tables have been created

### OpenAI API Issues

- Confirm that your `OPENAI_API_KEY` is valid
- Check that your account has sufficient credits
- Verify that the required OpenAI services are enabled in your account

## Next Steps

1. Implement the MCP tools for task management
2. Integrate the OpenAI Agent with the MCP tools
3. Add comprehensive error handling
4. Implement conversation history retrieval
5. Add proper logging and monitoring