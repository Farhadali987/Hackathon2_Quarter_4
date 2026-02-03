# Phase III: Todo AI Chatbot Specification

## 1. Textbook (Not Applicable for this project)

## 2. Docusaurus Folder Structure (Not Applicable for this project)

## 3. RAG Chatbot Integration (Not Applicable for this project)

## 4. Translation Button (Urdu) (Not Applicable for this project)

## 5. Personalization Button (Difficulty Mode) (Not Applicable for this project)

## 6. Signup/Signin Integration using Better-Auth.com

### 6.1. User Registration
- **Requirement**: Allow new users to register for an account using their email and password.
- **Frontend**: ChatKit UI will provide a registration form.
- **Backend**: FastAPI will expose a `/auth/register` endpoint.
    - Validates email format and password strength.
    - Hashes password before storing.
    - Integrates with Better Auth service for user creation.
- **Database**: Stores user credentials and profile information.

### 6.2. User Login
- **Requirement**: Allow existing users to log in with their registered credentials.
- **Frontend**: ChatKit UI will provide a login form.
- **Backend**: FastAPI will expose a `/auth/login` endpoint.
    - Authenticates user against stored credentials (via Better Auth).
    - On successful login, issues a stateless authentication token (e.g., JWT).
- **Authentication**: Better Auth handles credential verification and token generation.

### 6.3. User Logout
- **Requirement**: Allow authenticated users to log out, invalidating their current session.
- **Frontend**: ChatKit UI will provide a logout mechanism (e.g., a button).
- **Backend**: FastAPI will expose a `/auth/logout` endpoint.
    - Invalidate the authentication token on the client-side (no server-side session).

### 6.4. Protected Endpoints
- **Requirement**: All task management API endpoints must be protected, requiring a valid authentication token.
- **Backend**: FastAPI will implement middleware to validate authentication tokens for relevant endpoints.
    - If a token is missing or invalid, return a 401 Unauthorized error.
- **Authentication**: Better Auth provides token validation services.

## 7. Subagents + Skills to Automate

### 7.1. Chapter Drafting (Not Applicable for this project)

### 7.2. ROS2 Code Generation (Not Applicable for this project)

### 7.3. Urdu Translation (Not Applicable for this project)

### 7.4. Diagrams Generation (Not Applicable for this project)

### 7.5. Glossary Building (Not Applicable for this project)

## 8. Core Chatbot Functionality (Derived from Constitution)

### 8.1. Task Creation
- **Requirement**: Users can create new todo tasks via natural language.
- **Frontend**: Displays a confirmation message upon successful task creation.
- **Backend**: 
    - Receives user message.
    - Delegates to OpenAI Agents SDK.
    - Calls MCP Tool `add_task` with `description` and optional `due_date`.
    - Stores agent response and tool call in `Message` model.
- **Agent**: Interprets intent, extracts `description` and `due_date`, calls `add_task`.
- **MCP Tool `add_task`**: Inserts a new `Task` record into the database.

### 8.2. Task Listing
- **Requirement**: Users can list their todo tasks, filtered by status, via natural language.
- **Frontend**: Displays a list of tasks or a message if no tasks are found.
- **Backend**: 
    - Receives user message.
    - Delegates to OpenAI Agents SDK.
    - Calls MCP Tool `list_tasks` with optional `status` filter.
    - Stores agent response and tool call in `Message` model.
- **Agent**: Interprets intent, extracts `status` filter, calls `list_tasks`.
- **MCP Tool `list_tasks`**: Queries the database for `Task` records based on `user_id` and `status`.

### 8.3. Task Completion
- **Requirement**: Users can mark existing tasks as completed via natural language.
- **Frontend**: Displays confirmation.
- **Backend**: 
    - Receives user message.
    - Delegates to OpenAI Agents SDK.
    - Calls MCP Tool `complete_task` with `task_id`.
    - Stores agent response and tool call in `Message` model.
- **Agent**: Interprets intent, identifies `task_id` (may ask for clarification), calls `complete_task`.
- **MCP Tool `complete_task`**: Updates the `status` of a `Task` record to 'completed'.

### 8.4. Task Deletion
- **Requirement**: Users can delete existing tasks via natural language, with confirmation.
- **Frontend**: Displays confirmation or cancellation message.
- **Backend**: 
    - Receives user message.
    - Delegates to OpenAI Agents SDK.
    - Calls MCP Tool `delete_task` with `task_id`.
    - Stores agent response and tool call in `Message` model.
- **Agent**: Interprets intent, identifies `task_id`, *requests explicit user confirmation*, then calls `delete_task`.
- **MCP Tool `delete_task`**: Removes a `Task` record from the database.

### 8.5. Task Update
- **Requirement**: Users can update existing tasks (description, due date, status) via natural language.
- **Frontend**: Displays confirmation.
- **Backend**: 
    - Receives user message.
    - Delegates to OpenAI Agents SDK.
    - Calls MCP Tool `update_task` with `task_id` and updated fields.
    - Stores agent response and tool call in `Message` model.
- **Agent**: Interprets intent, identifies `task_id`, extracts updated fields, calls `update_task`.
- **MCP Tool `update_task`**: Updates specific fields of a `Task` record.

## 9. Conversation Management

### 9.1. Conversation History Storage
- **Requirement**: All user messages, agent responses, and tool calls must be stored as part of the conversation history.
- **Backend**: 
    - After each turn, stores `Message` records associated with the `Conversation`.
- **Database**: `Conversation` and `Message` models store the interaction flow.

### 9.2. Stateless Interaction
- **Requirement**: Backend and Agent operate statelessly, relying on the database for conversation context.
- **Backend**: Fetches `Message` history for each turn to provide full context to the agent.
- **Agent**: Processes each request with the provided history, without maintaining internal state.

## 10. Error Handling and Ambiguity

### 10.1. Graceful Error Reporting
- **Requirement**: The chatbot must handle errors from MCP Tools or database operations gracefully and inform the user.
- **Agent**: If a tool returns an error, formats an understandable error message for the user.

### 10.2. Ambiguity Resolution
- **Requirement**: If user intent is unclear, the agent must ask clarifying questions.
- **Agent**: Employs disambiguation techniques (e.g., asking for specific task IDs, or more details).
