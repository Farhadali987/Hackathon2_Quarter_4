# Phase III: Todo AI Chatbot Constitution

## 1. Project Overview
- **Name**: Phase III: Todo AI Chatbot
- **Objective**: An AI-powered chatbot designed to manage user's todo lists through natural language interactions.
- **Architecture**: Leverages OpenAI Agents SDK, a custom MCP (Multi-Component Platform) server, and a ChatKit UI.
- **Backend**: Implemented with FastAPI, featuring stateless endpoints for scalability.
- **Database**: Neon PostgreSQL for persistent storage.
- **Authentication**: Utilizes Better Auth for secure user management.

## 2. Component Roles & Responsibilities

### 2.1. Frontend (ChatKit UI)
- **Role**: User interface for interacting with the AI Chatbot.
- **Responsibilities**:
    - Displaying conversation history.
    - Sending user messages to the Backend.
    - Rendering AI responses and tool outputs.
    - Handling user input and UI state.
    - Integrating with authentication system (Better Auth).
    - Providing multi-language (Urdu) and personalization (difficulty) toggles.

### 2.2. Backend (FastAPI)
- **Role**: Core application logic, API gateway, and orchestration hub.
- **Responsibilities**:
    - Exposing RESTful API endpoints for Frontend communication.
    - Managing user authentication and session (statelessly).
    - Interacting with the OpenAI Agents SDK to process natural language.
    - Invoking MCP Tools based on agent decisions.
    - Storing and retrieving conversation history and task data from the Database.
    - Ensuring stateless operation for all business logic.

### 2.3. OpenAI Agents SDK
- **Role**: Interpreting natural language, reasoning, and tool selection.
- **Responsibilities**:
    - Receiving user messages and conversation history from the Backend.
    - Utilizing its internal language model to understand user intent.
    - Deciding which MCP Tool (e.g., `add_task`, `list_tasks`) to invoke based on user intent.
    - Generating responses to the user based on tool outputs or general conversation.
    - Maintaining a stateless interaction model, relying on the Backend for context.

### 2.4. MCP Server
- **Role**: Executor of specific task-management actions.
- **Responsibilities**:
    - Hosting and exposing the defined MCP Tools (e.g., `add_task`).
    - Executing tool functions based on requests from the OpenAI Agents SDK (via Backend).
    - Performing database operations through the Backend for task management.
    - Ensuring all tool executions are stateless and idempotent where possible.

### 2.5. Database (Neon PostgreSQL)
- **Role**: Persistent storage for all application data.
- **Responsibilities**:
    - Storing user information.
    - Storing task details (description, status, due date, etc.).
    - Storing conversation history (messages, agent responses, tool calls).
    - Ensuring data integrity and availability.

### 2.6. Authentication (Better Auth)
- **Role**: Secure user identity verification and access control.
- **Responsibilities**:
    - Managing user registration and login.
    - Issuing and validating authentication tokens.
    - Protecting API endpoints and ensuring only authenticated users can access their data.
    - Providing mechanisms for stateless authentication (e.g., JWT).

## 3. Agent ("todo-mcp-agent") Definition

### 3.1. Behavior Rules
- **Task Creation**:
    - Agent identifies intent to create a new task.
    - Agent prompts for necessary details (e.g., task description, optional due date).
    - Agent calls `add_task` MCP Tool.
    - Agent confirms task creation or reports error.
- **Task Listing**:
    - Agent identifies intent to view tasks.
    - Agent calls `list_tasks` MCP Tool (can filter by status).
    - Agent presents tasks clearly, handling empty lists gracefully.
- **Task Completion**:
    - Agent identifies intent to mark a task as complete.
    - Agent requests clarification if multiple tasks match.
    - Agent calls `complete_task` MCP Tool.
    - Agent confirms task completion or reports error.
- **Task Deletion**:
    - Agent identifies intent to remove a task.
    - Agent requests clarification if multiple tasks match.
    - **Confirmation**: Agent MUST ask for explicit user confirmation before deleting a task.
    - Agent calls `delete_task` MCP Tool.
    - Agent confirms task deletion or reports error.
- **Task Update**:
    - Agent identifies intent to modify an existing task.
    - Agent requests clarification if multiple tasks match.
    - Agent prompts for new details (e.g., new description, new due date, change status).
    - Agent calls `update_task` MCP Tool.
    - Agent confirms task update or reports error.

### 3.2. Stateless Principle and Conversation Flow
- The agent itself is stateless; it does not retain memory across turns.
- Conversation history is fetched by the Backend and provided to the agent for context with each new user message.
- This ensures horizontal scalability and resilience of the agent component.

### 3.3. Confirmation and Error Handling
- **Confirmation**: For destructive actions (e.g., deletion), the agent must explicitly ask for user confirmation. For creation/modification, a confirmation message is sufficient.
- **Error Handling**: If a tool invocation fails, the agent must inform the user about the error in a user-friendly manner and suggest next steps.
- **Ambiguity**: If user intent is ambiguous, the agent must ask clarifying questions.

## 4. MCP Tools Definition

All MCP Tools are exposed by the MCP Server and invoked by the OpenAI Agents SDK (via the Backend). They operate statelessly.

### 4.1. `add_task`
- **Description**: Creates a new todo task for the authenticated user.
- **Input Parameters**:
    - `description` (string, required): The main text of the todo task.
    - `due_date` (string, optional): The due date of the task in ISO format (YYYY-MM-DD).
- **Output Parameters**:
    - `task_id` (string): Unique identifier of the created task.
    - `message` (string): Confirmation message (e.g., "Task 'Buy groceries' created with ID 'abc-123'.")
- **Stateless Behavior**: Creates a new task record in the database; does not rely on prior state.

### 4.2. `list_tasks`
- **Description**: Retrieves a list of todo tasks for the authenticated user.
- **Input Parameters**:
    - `status` (string, optional): Filter tasks by status (e.g., "pending", "completed", "all"). Defaults to "pending".
- **Output Parameters**:
    - `tasks` (array of objects): List of task objects, each containing `id`, `description`, `status`, `due_date`.
    - `message` (string): Informative message (e.g., "Here are your pending tasks.").
- **Stateless Behavior**: Queries the database for tasks; does not modify state.

### 4.3. `complete_task`
- **Description**: Marks an existing todo task as completed.
- **Input Parameters**:
    - `task_id` (string, required): The unique ID of the task to complete.
- **Output Parameters**:
    - `task_id` (string): ID of the completed task.
    - `message` (string): Confirmation message (e.g., "Task 'abc-123' marked as completed.").
- **Stateless Behavior**: Updates the status of a specific task in the database; relies on `task_id` for identification.

### 4.4. `delete_task`
- **Description**: Deletes an existing todo task.
- **Input Parameters**:
    - `task_id` (string, required): The unique ID of the task to delete.
- **Output Parameters**:
    - `task_id` (string): ID of the deleted task.
    - `message` (string): Confirmation message (e.g., "Task 'abc-123' deleted.").
- **Stateless Behavior**: Removes a specific task record from the database; relies on `task_id` for identification.

### 4.5. `update_task`
- **Description**: Modifies an existing todo task.
- **Input Parameters**:
    - `task_id` (string, required): The unique ID of the task to update.
    - `description` (string, optional): New description for the task.
    - `due_date` (string, optional): New due date for the task in ISO format (YYYY-MM-DD).
    - `status` (string, optional): New status for the task (e.g., "pending", "completed").
- **Output Parameters**:
    - `task_id` (string): ID of the updated task.
    - `message` (string): Confirmation message (e.g., "Task 'abc-123' updated successfully.").
- **Stateless Behavior**: Updates specific fields of a task record in the database; relies on `task_id` for identification.

## 5. Database Models

### 5.1. Task Model
- `id` (UUID, Primary Key): Unique identifier for the task.
- `user_id` (UUID, Foreign Key): Links to the user who owns the task.
- `description` (String): The text content of the todo.
- `status` (Enum: 'pending', 'completed'): Current status of the task.
- `created_at` (DateTime): Timestamp of task creation.
- `updated_at` (DateTime): Timestamp of last task update.
- `due_date` (Date, Nullable): Optional due date for the task.

### 5.2. Conversation Model
- `id` (UUID, Primary Key): Unique identifier for the conversation.
- `user_id` (UUID, Foreign Key): Links to the user participating in the conversation.
- `started_at` (DateTime): Timestamp when the conversation began.
- `last_activity_at` (DateTime): Timestamp of the last message/action in the conversation.

### 5.3. Message Model
- `id` (UUID, Primary Key): Unique identifier for the message.
- `conversation_id` (UUID, Foreign Key): Links to the conversation this message belongs to.
- `sender` (Enum: 'user', 'agent', 'tool'): Who sent the message.
- `content` (Text): The content of the message (user input, agent response, tool output).
- `timestamp` (DateTime): When the message was sent/recorded.
- `tool_name` (String, Nullable): Name of the tool called if `sender` is 'tool'.
- `tool_input` (JSON, Nullable): Input parameters to the tool if `sender` is 'tool'.

## 6. Stateless Conversation Flow

1.  **User Sends Message (Frontend)**: User types a message into the ChatKit UI.
2.  **Message to Backend**: Frontend sends the user's message and current `conversation_id` (or initiates a new one) to the FastAPI Backend.
3.  **Fetch History (Backend)**: Backend retrieves the relevant `Message` history for the given `conversation_id` from Neon PostgreSQL.
4.  **Run Agent (Backend -> OpenAI Agents SDK)**: Backend sends the user's new message and the fetched conversation history to the OpenAI Agents SDK.
5.  **Agent Processing (OpenAI Agents SDK)**:
    -   The agent processes the message and history.
    -   It determines user intent and decides whether to respond directly or invoke an MCP Tool.
6.  **Tool Invocation (OpenAI Agents SDK -> Backend -> MCP Server)**:
    -   If an MCP Tool is to be invoked, the agent returns the tool name and parameters.
    -   The Backend receives this, makes an HTTP call to the MCP Server with the tool details.
    -   The MCP Server executes the tool.
7.  **Tool Response (MCP Server -> Backend)**: MCP Server returns the tool's output to the Backend.
8.  **Agent Second Pass (Backend -> OpenAI Agents SDK)**: Backend sends the tool's output back to the agent for final response generation based on the tool's result.
9.  **Store Response & Tool Calls (Backend)**: Backend stores the user's message, the agent's response, and any tool calls/outputs as `Message` records in the database.
10. **Send Response to Frontend**: Backend sends the final agent response to the ChatKit UI.
11. **Display Response (Frontend)**: Frontend displays the agent's response to the user.

## 7. Natural Language Commands & Expected Agent Action

| User Command (Example)          | Agent Action                                                               | MCP Tool Invoked    |
| :------------------------------ | :------------------------------------------------------------------------- | :------------------ |
| "Add 'buy milk' to my todo list" | Confirms understanding, asks for due date (if desired), calls `add_task`.  | `add_task`          |
| "What are my pending tasks?"    | Lists all pending tasks.                                                   | `list_tasks`        |
| "Mark task 'groceries' as done" | Confirms task, calls `complete_task`.                                      | `complete_task`     |
| "Delete 'walk the dog'"         | Asks for confirmation, then calls `delete_task`.                           | `delete_task`       |
| "Update task 'buy milk' to 'buy almond milk'" | Confirms task, calls `update_task` with new description.           | `update_task`       |
| "Set 'presentation' due for tomorrow" | Identifies task, calculates tomorrow's date, calls `update_task`. | `update_task`       |
| "Show all my tasks"             | Lists all tasks (pending and completed).                                   | `list_tasks`        |
| "Never mind, don't delete it"  | Cancels the pending deletion, responds with confirmation.                  | (None - cancellation) |

## 8. Key Architecture Benefits

### 8.1. Statelessness
- **Benefit**: Each request from the Frontend to the Backend, and from the Backend to the OpenAI Agents SDK/MCP Server, is independent of previous requests.
- **Impact**: Simplifies scaling (no session stickiness required), improves fault tolerance (any server can handle any request), and enhances resilience.

### 8.2. Horizontal Scaling
- **Benefit**: Individual components (FastAPI Backend, MCP Server, OpenAI Agents SDK instances) can be scaled out independently based on load.
- **Impact**: Handles increased user traffic efficiently without requiring larger, more expensive single machines.

### 8.3. Tool Composition
- **Benefit**: The agent's ability to select and use various MCP Tools allows for flexible and extensible functionality.
- **Impact**: New task management features or integrations can be added by simply creating new MCP Tools without modifying the core agent logic. This also supports complex multi-step user requests.
