# Architecture: AI-Powered Todo Chatbot

## System Diagram

```
[User] 
   ↓ (Natural Language Command)
[OpenAI ChatKit Frontend]
   ↓ (Authenticated Request with JWT)
[FastAPI Backend - Stateless Chat Endpoint]
   ↓ (Conversation Context + Parsed Intent)
[OpenAI Agents SDK]
   ↓ (Tool Selection & Execution)
[MCP Tools Layer]
   ↓ (Database Operations)
[Neon Postgres Database]
   ↓ (Conversation State & Task Data)
[Conversation & Message Storage]
```

## Stateless Flow

The system follows a stateless architecture where:

1. The frontend sends user messages with JWT token and conversation ID
2. The backend validates the JWT and retrieves conversation context from the database
3. The OpenAI Agent processes the natural language and selects appropriate MCP tools
4. MCP tools execute operations on the database
5. Response is generated and sent back to the frontend
6. Conversation state is updated in the database

## MCP + Agents Integration

### MCP Tools
- MCP tools handle all database operations for task management
- Tools are stateless and idempotent where possible
- Tools follow consistent interfaces and error handling patterns

### Agent Behavior
- The agent processes natural language input from users
- Based on intent, the agent selects appropriate MCP tools
- The agent confirms actions with users before executing destructive operations
- The agent maintains conversation context across interactions

## Data Flow

1. User sends message through ChatKit frontend
2. Request includes JWT token for authentication
3. Backend validates JWT and retrieves conversation context
4. Natural language is processed by OpenAI Agent
5. Agent selects appropriate MCP tool based on intent
6. MCP tool executes database operation
7. Response is formatted and returned to user
8. Conversation state is updated in database