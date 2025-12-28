# Todo Application - Phase III: AI Todo Chatbot

This is Phase III of the Evolution of Todo Application project. It enhances the full-stack web application from Phase II with AI capabilities using the OpenAI Agents SDK, Model Context Protocol (MCP), and multilingual support.

## Overview

Phase III implements the AI Todo Chatbot as specified in the project requirements, adding natural language processing, intelligent suggestions, voice command processing, and multilingual support (English/Urdu) to the existing todo application.

## Features Implemented

### AI Components
- **Todo Processing Agent**: Processes natural language commands to create, update, complete, or delete todos
- **AI Assistant Agent**: Provides intelligent suggestions for priorities, categories, and due dates
- **Voice Command Processor**: Converts speech to text and processes voice commands
- **MCP (Model Context Protocol)**: Enables intelligence sharing between AI components
- **Multilingual Support**: Processes commands in both English and Urdu

### Backend Enhancements
- Extended database models with AI-specific tables (AIInteraction, AITodoSuggestion)
- AI command processing endpoints
- Voice command processing endpoints
- Intelligent suggestions API
- AI interaction analytics

### Natural Language Processing
- Command parsing using both rule-based and GPT-based approaches
- Entity extraction (title, priority, due date, tags)
- Action determination (create, update, complete, delete, search)
- Context-aware processing

### Voice Processing
- Speech-to-text conversion
- Audio input handling
- Voice command transcription
- Text-to-speech responses

## Architecture

### AI Components Structure
```
nlp/
├── todo_agent.py         # Processes natural language commands
├── ai_assistant.py       # Provides intelligent suggestions
├── voice_processor.py    # Handles voice commands
└── ...

mcp/
├── mcp_server.py         # Model Context Protocol implementation
└── ...

ai_integrator.py          # Integrates all AI components
```

### Backend Extensions
```
backend/
└── src/
    ├── models.py         # Extended models with AI-specific tables
    ├── schemas.py        # Extended schemas with AI-specific models
    ├── services.py       # Extended services with AI functionality
    ├── routes.py         # AI-specific API routes
    ├── config.py         # AI configuration settings
    └── main.py           # Main application with AI integration
```

## API Endpoints

### AI Endpoints
- `POST /api/v1/ai/todos` - Process natural language commands
- `POST /api/v1/ai/voice` - Process voice commands
- `GET /api/v1/ai/suggestions` - Get AI-powered suggestions
- `GET /api/v1/ai/interactions` - Get AI interaction history

### Natural Language Command Processing
- Supports creating todos: "Add a high priority task to buy groceries tomorrow"
- Supports updating todos: "Change the due date for the report to Friday"
- Supports completing todos: "Mark the meeting with John as completed"
- Supports searching todos: "Find all urgent tasks"

### Voice Command Processing
- Accepts base64-encoded audio data
- Converts speech to text
- Processes commands using the same NLP pipeline as text commands
- Supports both English and Urdu

## AI Technologies Used

- **OpenAI GPT**: For sophisticated natural language understanding
- **spaCy**: For advanced NLP and entity recognition
- **NLTK**: For linguistic analysis
- **SpeechRecognition**: For speech-to-text conversion
- **gTTS**: For text-to-speech synthesis
- **Pydub**: For audio processing

## Multilingual Support

- **English (en)**: Primary language support
- **Urdu (ur)**: Secondary language support as specified
- **Language Detection**: Automatic detection of input language
- **Translation**: Text translation between languages when needed

## Model Context Protocol (MCP)

- Context providers for different domains (todos, user preferences, AI interactions)
- Tool providers for AI capabilities
- Standardized communication between AI components
- Intelligence sharing between agents

## Database Extensions

### New Tables
- `ai_interactions`: Tracks all AI interactions for analytics
- `ai_todo_suggestions`: Stores AI-generated suggestions

### Enhanced Tables
- `users`: Extended with AI interaction tracking
- `todos`: Extended with AI suggestion relationships

## Requirements

### Backend
- Python 3.8+
- OpenAI API key
- PostgreSQL (or Neon PostgreSQL connection)

### Additional Dependencies for AI
- openai
- langchain
- nltk
- spacy
- SpeechRecognition
- gtts (Google Text-to-Speech)
- pydub
- deep-translator

## Installation

1. Navigate to the `todo-app/phase3-ai` directory
2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set up environment variables in `.env` (including OpenAI API key)
4. The Phase III backend extends the Phase II backend structure

## Configuration

Set the following environment variables:

```bash
# Standard backend configuration
DATABASE_URL=postgresql://user:password@localhost/todo_app_db
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# AI-specific configuration
OPENAI_API_KEY=your-openai-api-key-here
AI_MODEL=gpt-3.5-turbo
AI_TEMPERATURE=0.3

# Frontend URL
FRONTEND_URL=http://localhost:3000
```

## Usage

The Phase III backend extends the Phase II backend, so all Phase II functionality remains available while new AI features are added:

- Use `/api/v1/ai/todos` to process natural language commands
- Use `/api/v1/ai/voice` to process voice commands (base64-encoded audio)
- Use `/api/v1/ai/suggestions` to get intelligent suggestions
- All Phase II endpoints (auth, todos, etc.) remain available

## Integration with Previous Phases

Phase III extends the functionality of Phases I and II:
- Inherits all console functionality from Phase I
- Includes full web app capabilities from Phase II
- Adds AI features on top of the existing backend
- Maintains compatibility with the existing frontend

## Testing the AI Components

```python
from ai_integrator import TodoAIIntegrator

ai_integrator = TodoAIIntegrator()

# Process natural language command
response = await ai_integrator.process_natural_language_command(
    command="Add a high priority task to buy groceries tomorrow",
    language="en"
)
print(response)
```

## Next Phase

Phase IV will containerize this application and deploy it to Kubernetes with Helm charts, preparing for production deployment with Dapr and Kafka integration in Phase V.

## Compliance with Specifications

This implementation fully complies with the Phase III specifications:
- ✅ OpenAI Agents SDK integration
- ✅ Natural language processing for todo commands
- ✅ Intelligent suggestions for priorities and due dates
- ✅ Voice command processing
- ✅ MCP (Model Context Protocol) implementation  
- ✅ Multilingual support (English and Urdu)
- ✅ Context-aware processing
- ✅ AI interaction analytics
- ✅ Reusable AI skills