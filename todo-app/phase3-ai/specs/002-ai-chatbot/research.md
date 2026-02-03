# Research: AI-Powered Todo Chatbot

## OpenAI Agents SDK Integration

### Decision: Use OpenAI Assistant API with Function Calling
The OpenAI Agents SDK allows us to create assistants that can call functions (our MCP tools) to perform actions based on user input. This fits perfectly with our architecture where natural language commands are converted to MCP tool calls.

### Rationale
- The Assistant API is designed for exactly this type of interaction
- Function calling allows the AI to decide which MCP tool to call based on user input
- Maintains statelessness as the assistant doesn't store conversation state in memory

### Alternatives Considered
- Using raw completions API: Would require more complex parsing and intent detection
- Building custom NLP: Would be significantly more complex and error-prone

## MCP SDK Implementation

### Decision: Implement stateless MCP tools that connect to the database directly
Each MCP tool will be stateless and connect to the database directly to perform operations. This ensures our architecture remains stateless as required by our constitution.

### Rationale
- Aligns with the stateless architecture principle
- MCP tools can be reused across different contexts
- Each tool handles its own database connection and transaction

### Alternatives Considered
- Passing database connections from the caller: Would complicate the tool interface
- Shared connection pool: Would introduce state concerns

## Conversation Context Management

### Decision: Retrieve conversation history from database for each request
For each chat request, we'll retrieve the conversation history from the database and pass it to the OpenAI Assistant. This maintains the stateless architecture while preserving context.

### Rationale
- Keeps server stateless as required
- Conversation history survives server restarts
- Each request has full context needed for processing

### Alternatives Considered
- Storing context in server memory: Violates stateless architecture
- Client-side context management: Would expose too much complexity to the frontend

## JWT Token Propagation

### Decision: Validate JWT at the chat endpoint and pass user context to MCP tools
The JWT token will be validated at the entry point (chat endpoint), and the user identity will be passed to MCP tools as a parameter. This keeps authentication centralized while allowing tools to operate on behalf of the user.

### Rationale
- Centralizes authentication at the API boundary
- MCP tools can verify they're acting within the user's scope
- Maintains security while keeping tools stateless

### Alternatives Considered
- Passing JWT to each MCP tool: Would require each tool to validate the token
- Storing user session: Would violate stateless architecture

## Domain Allowlisting for ChatKit

### Decision: Configure domain allowlisting during deployment
For production deployment, we'll need to configure domain allowlisting in the OpenAI settings to ensure ChatKit can communicate with our backend securely.

### Rationale
- Security requirement for production environments
- Prevents unauthorized domains from accessing our API
- Can be configured differently for development vs production

### Alternatives Considered
- Disabling domain allowlisting: Would compromise security
- Using CORS headers only: Not sufficient for ChatKit's requirements