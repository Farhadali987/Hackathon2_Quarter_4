# Phase III: AI-Powered Todo Chatbot

This is the Phase III implementation of the Evolution of Todo project, focusing on an AI-powered chatbot for natural language task management with enhanced voice command capabilities.

## Overview

The AI-Powered Todo Chatbot allows users to manage their tasks through both natural language text commands and voice commands. The system leverages OpenAI Agents SDK to process natural language and execute corresponding MCP tools for task management. The architecture follows a stateless design with conversation state persisted in the database.

### Key Features:
- Natural language processing for todo commands (add, list, complete, delete, update)
- Voice command functionality for hands-free task management
- Conversation state management in database
- Integration with existing task management system
- User authentication and authorization via JWT
- MCP tools for task CRUD operations
- Conversation persistence across server restarts
- Support for Urdu language detection

## Tech Stack

- Frontend: OpenAI ChatKit, React, Next.js
- Backend: FastAPI, Python
- AI: OpenAI Agents SDK
- MCP: Official MCP SDK
- Database: Neon Postgres
- Authentication: Better Auth JWT
- Voice Processing: Web Speech API, SpeechRecognition library

## Setup Instructions

### Prerequisites

- Python 3.11+
- Node.js 18+ (for frontend)
- Access to OpenAI API
- Access to Neon Postgres database
- Access to Better Auth service

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the backend directory with the following variables:
   ```env
   OPENAI_API_KEY=your_openai_api_key
   OPENAI_AGENT_ID=your_preconfigured_agent_id
   DATABASE_URL=postgresql://username:password@neon_db_url
   BETTER_AUTH_SECRET=your_better_auth_secret
   BETTER_AUTH_URL=your_better_auth_url
   FRONTEND_URL=http://localhost:3000  # or your frontend URL
   BACKEND_URL=http://localhost:8000  # or your backend URL
   ```

4. Run database migrations:
   ```bash
   alembic upgrade head
   ```

5. Start the backend server:
   ```bash
   uvicorn src.main:app --reload --port 8000
   ```

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install Node.js dependencies:
   ```bash
   npm install
   ```

3. Create a `.env.local` file in the frontend directory with the following variables:
   ```env
   NEXT_PUBLIC_BACKEND_URL=http://localhost:8000
   NEXT_PUBLIC_OPENAI_DOMAIN_KEY=your_openai_domain_key
   ```

4. Start the frontend development server:
   ```bash
   npm run dev
   ```

## ChatKit Domain Allowlist Configuration

For production deployment, you'll need to configure domain allowlisting for OpenAI ChatKit:

1. Go to your OpenAI dashboard
2. Navigate to the ChatKit configuration
3. Add your production domain to the allowed domains list
4. For local development, no domain allowlisting is typically required

## Environment Variables

### Backend (.env)
- `OPENAI_API_KEY`: Your OpenAI API key
- `OPENAI_AGENT_ID`: Pre-configured OpenAI agent ID
- `DATABASE_URL`: Connection string for Neon Postgres
- `BETTER_AUTH_SECRET`: Better Auth secret key
- `BETTER_AUTH_URL`: Better Auth service URL
- `FRONTEND_URL`: URL of your frontend application
- `BACKEND_URL`: URL of your backend application

### Frontend (.env.local)
- `NEXT_PUBLIC_BACKEND_URL`: URL of your backend API
- `NEXT_PUBLIC_OPENAI_DOMAIN_KEY`: Domain key for OpenAI ChatKit

## Usage

1. Log in to the application using your credentials
2. Navigate to the chat interface
3. Use natural language text commands to manage your tasks:
   - "Add buy milk to my tasks"
   - "Show my pending tasks"
   - "Mark buy milk as done"
   - "Delete the meeting task"
   - "Update the deadline for the report"
   - "Urdu: دودھ خریدنا ہے" (Urdu language support)
4. Use voice commands by clicking the microphone button and speaking:
   - "Add buy groceries to my tasks"
   - "Mark the meeting as complete"
   - "Show me my tasks"
   - "Change the due date of the report to Friday"

## Architecture

The system follows a stateless architecture where:
- The backend services do not store conversation state in memory
- Each request is handled independently with conversation context retrieved from the database
- MCP tools handle all database operations for task management
- The OpenAI Agent processes natural language and selects appropriate tools
- Conversation history is persisted in the database

## MCP Tools

The system implements 5 stateless MCP tools:
- `add_task`: Creates a new task
- `list_tasks`: Retrieves a list of tasks with optional filtering
- `complete_task`: Marks a task as completed
- `delete_task`: Deletes a task from the database
- `update_task`: Updates an existing task's properties

## Language Support

The system includes Urdu language detection using the `langdetect` library to identify when users are communicating in Urdu and can respond appropriately.

## Running the Application

To run the application locally:

1. Ensure you have both backend and frontend dependencies installed as described in the setup instructions
2. Start the backend server:
   ```bash
   cd backend/src
   python -c "from main import app; import uvicorn; uvicorn.run(app, host='127.0.0.1', port=8000, log_level='info')"
   ```
3. In a separate terminal, start the frontend server:
   ```bash
   cd frontend
   npm run dev
   ```
4. Access the application at http://localhost:3000

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Commit your changes (`git commit -m 'Add some amazing feature'`)
5. Push to the branch (`git push origin feature/amazing-feature`)
6. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.
