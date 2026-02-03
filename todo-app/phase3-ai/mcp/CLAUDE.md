# MCP Server Development Guidelines

## Overview
This document provides guidelines for developing and maintaining the Model Context Protocol (MCP) server that enables the AI agent to interact with the todo application.

## Tech Stack
- **Protocol**: Model Context Protocol (MCP)
- **Language**: Python 3.11+
- **Library**: mcp-sdk
- **Architecture**: Stateless tool execution

## Project Structure
```
mcp/
└── mcp_server.py            # Main MCP server implementation
```

## Key Components

### MCP Server
- Implements the Model Context Protocol server
- Exposes tools for the OpenAI agent to use
- Handles tool registration and execution
- Maintains no state between requests

### Available Tools
- **add_task**: Add a new task to the user's todo list
- **list_tasks**: List all tasks for the user
- **complete_task**: Mark a task as completed
- **delete_task**: Delete a task from the user's list
- **update_task**: Update a task's details

## Best Practices
- Keep tools stateless for scalability
- Implement proper error handling in all tools
- Validate all input parameters
- Use consistent response formats
- Log tool executions for debugging
- Secure tools with proper authentication

## Security Considerations
- Validate user permissions for each tool execution
- Sanitize all inputs to prevent injection attacks
- Implement rate limiting if necessary
- Use secure communication between MCP server and AI agent

## Integration with Backend
- MCP tools communicate with backend services
- Use database sessions for data operations
- Follow the same authentication patterns as the backend
- Maintain consistency in data models and validation

## Testing
- Test each tool individually
- Verify proper error handling
- Test with various input scenarios
- Validate response formats