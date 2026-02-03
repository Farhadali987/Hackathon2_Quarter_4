# Specialized Agents for AI-Powered Todo Application

This directory contains specialized agents that power the AI-driven features of the Todo Application. Each agent serves a specific purpose in the overall system architecture.

## Agents Overview

### 1. Chat Controller Agent (`chat_controller_agent.py`)
The Chat Controller Agent manages conversation flow between the frontend and backend. It handles:
- Conversation state management
- Message routing to appropriate AI processing components
- Integration with the todo agent and voice processor
- Persistent storage of conversation history
- Context awareness and user preference tracking

Key features:
- Maintains conversation context across multiple exchanges
- Integrates with both text and voice input modalities
- Stores conversation history in the database
- Caches active conversations in memory for performance

### 2. ChatKit Todo UI Generator (`chatkit_todo_ui_generator.py`)
The UI Generator Agent creates dynamic UI components for the chat-based todo interface. It generates:
- React components for chat interfaces
- Todo card and list components
- Action confirmation modals
- Responsive layouts
- Theme customization options

Key features:
- Jinja2 templating for dynamic UI generation
- Context-aware UI component generation
- Responsive design support
- Theme customization capabilities
- Quick action button generation

### 3. Todo Backend Agent (`todo_backend_agent.py`)
The Backend Agent manages all backend operations for the AI-powered todo system. It handles:
- Todo CRUD operations
- User management
- AI processing and command interpretation
- Conversation management
- Statistics and analytics

Key features:
- Unified interface for all backend operations
- Natural language command processing
- Comprehensive error handling
- User statistics and analytics
- Conversation cleanup utilities

## Usage

### Initializing the Agents Manager
```python
from backend.src.agents import AgentsManager

# Initialize with a database session
agents_manager = AgentsManager(db_session)

# Access individual agents
chat_agent = agents_manager.get_agent('chat_controller')
ui_generator = agents_manager.get_agent('ui_generator')
backend_agent = agents_manager.get_agent('backend_agent')
```

### Processing User Commands
```python
# Process a user command through the system
result = await agents_manager.process_user_command(
    user_id="user-uuid-here",
    command="Add a high priority task to buy groceries tomorrow",
    conversation_id="conversation-uuid-here"
)
```

### Generating Dynamic UI
```python
# Generate UI components based on conversation context
ui_components = agents_manager.generate_chat_ui(
    conversation_context={
        "title": "My Todo Assistant",
        "messages": [...],
        "todos": [...],
        "current_intent": "create_todo"
    },
    user_preferences={
        "input_placeholder": "What would you like to do?"
    }
)
```

### Getting User Statistics
```python
# Get comprehensive user statistics
stats = agents_manager.get_user_statistics(user_id="user-uuid-here")
```

## Architecture

The agents follow a modular architecture where each agent has a specific responsibility:

```
┌─────────────────┐    ┌──────────────────────┐    ┌─────────────────┐
│   Frontend      │    │   Agents Manager     │    │   Backend       │
│                 │◄──►│                      │◄──►│                 │
│  - Chat UI      │    │  - Coordinates       │    │  - Database     │
│  - Todo List    │    │    agent operations  │    │  - Services     │
│  - Components   │    │  - Unified interface │    │  - Models       │
└─────────────────┘    └──────────────────────┘    └─────────────────┘
                              ▲
                   ┌─────────────────────────┐
                   │      Individual         │
                   │      Agents:            │
                   │  • Chat Controller     │
                   │  • UI Generator        │
                   │  • Backend Operations  │
                   └─────────────────────────┘
```

## Best Practices

1. **Error Handling**: All agents implement comprehensive error handling and return standardized result objects.

2. **Caching**: The Chat Controller Agent implements in-memory caching for active conversations to improve performance.

3. **Resource Cleanup**: Regular cleanup of expired conversations and resources is performed through the cleanup methods.

4. **Context Awareness**: Agents maintain and utilize conversation context to provide personalized experiences.

5. **Modularity**: Each agent has a single responsibility and can be used independently or in combination.

## Future Enhancements

- Integration with additional AI models for improved natural language understanding
- Advanced analytics and insights generation
- Multi-language support for global accessibility
- Enhanced voice processing capabilities
- Machine learning-based personalization