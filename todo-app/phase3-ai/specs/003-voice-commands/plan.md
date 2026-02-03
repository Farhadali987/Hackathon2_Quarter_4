# Implementation Plan: Voice Commands for AI Todo Chatbot

**Branch**: `003-voice-commands` | **Date**: 25 January 2026 | **Spec**: [link]
**Input**: Feature specification from `/specs/[###-feature-name]/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implement voice command functionality for the AI Todo Chatbot, allowing users to interact with their todo list using spoken commands. The system will integrate speech recognition capabilities into the existing chat interface, converting voice input to text that can be processed by the existing AI natural language processing pipeline. The architecture will maintain the stateless approach of the existing system.

## Monorepo Structure

### Updated folder tree (including new voice command functionality)

```text
backend/
├── src/
│   ├── models/
│   │   ├── voice_command.py
│   │   ├── audio_transcript.py
│   │   └── voice_session.py
│   ├── services/
│   │   ├── voice_service.py
│   │   ├── speech_recognition_service.py
│   │   └── audio_processing_service.py
│   ├── api/
│   │   └── voice_commands.py
│   └── tools/
│       └── (existing tools remain unchanged)
└── tests/

frontend/
├── src/
│   ├── components/
│   │   ├── VoiceInputButton.tsx
│   │   ├── VoiceRecordingIndicator.tsx
│   │   └── (existing components remain unchanged)
│   ├── pages/
│   │   └── chat.tsx (updated to include voice functionality)
│   └── services/
│       └── (existing services remain unchanged)
└── tests/

mcp/
└── (no changes to MCP server)

nlp/
└── (no changes to AI assistant)

specs/
└── 003-voice-commands/
    ├── spec.md
    ├── plan.md
    ├── research.md
    ├── data-model.md
    ├── quickstart.md
    └── contracts/
        └── openapi.yaml
```

## Dependencies

### All packages (speech recognition, audio processing, existing ChatKit, OpenAI Agents SDK, MCP SDK, FastAPI, SQLModel, Better Auth)

- **Frontend**:
  - `@chatscope/chat-ui-kit-react`: ChatKit UI components
  - `react`: Frontend framework
  - `next`: React framework for production
  - `axios`: HTTP client for API requests
  - `@mediapipe/tasks-js`: MediaPipe for client-side speech recognition (fallback option)
  - `webkit-speech-recognition` or similar: Browser-based speech recognition

- **Backend**:
  - `fastapi`: Web framework for API
  - `uvicorn`: ASGI server
  - `sqlmodel`: SQL database library
  - `pydantic`: Data validation
  - `python-multipart`: Form data parsing
  - `better-auth`: Authentication library (from Phase II)
  - `openai`: OpenAI API client
  - `python-jose`: JWT token handling
  - `passlib`: Password hashing
  - `mcp-sdk`: Model Context Protocol SDK
  - `SpeechRecognition`: Python speech recognition library
  - `pyaudio`: Audio processing
  - `wave`: Audio file handling
  - `webrtcvad`: Voice activity detection

- **Development**:
  - `pytest`: Testing framework
  - `pytest-asyncio`: Async testing support
  - `mypy`: Static type checking
  - `black`: Code formatting
  - `isort`: Import sorting

## Authentication Flow

### JWT validation for voice endpoint, reuse existing Better Auth setup

1. **User Login**: User authenticates through Better Auth (from Phase II)
2. **JWT Generation**: Better Auth generates JWT token with user_id and permissions
3. **Token Storage**: Token is stored in frontend (localStorage/cookie)
4. **API Requests**: Token is included in Authorization header for voice requests
5. **JWT Validation**: Voice endpoint validates JWT token on each request
6. **User Context**: Token payload provides user_id for data isolation

```python
# Example JWT validation in FastAPI (same as existing chat endpoint)
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt

security = HTTPBearer()

def validate_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("user_id")
        if user_id is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
        return user_id
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
```

## Database Setup

### Migration plan for new voice command related tables

1. **Create Models**: Define SQLModel classes for VoiceCommand, AudioTranscript, and VoiceSession
2. **Generate Migration**: Use Alembic to generate migration script
3. **Update Existing Models**: No changes to existing models needed
4. **Apply Migration**: Run migration in development, staging, and production
5. **Verify Data**: Confirm tables created with proper constraints and indexes

```python
# Example SQLModel definitions
from sqlmodel import SQLModel, Field, Relationship
from typing import Optional
import uuid

class VoiceCommand(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    user_id: uuid.UUID = Field(foreign_key="user.id")
    session_id: uuid.UUID = Field(foreign_key="voicesession.id")
    audio_file_path: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

class AudioTranscript(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    voice_command_id: uuid.UUID = Field(foreign_key="voicecommand.id")
    transcript_text: str
    confidence_score: float
    created_at: datetime = Field(default_factory=datetime.utcnow)

class VoiceSession(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    user_id: uuid.UUID = Field(foreign_key="user.id")
    started_at: datetime = Field(default_factory=datetime.utcnow)
    ended_at: Optional[datetime] = Field(default=None)
```

## Voice Command Processing Flow

### Step-by-step request cycle (receive audio, convert to text, process with AI, return response)

1. **Receive Audio**: Voice endpoint receives audio data with JWT token
2. **Validate Token**: Verify JWT token and extract user_id
3. **Convert to Text**: Process audio using speech recognition to generate text
4. **Process with AI**: Pass text to existing AI agent for natural language processing
5. **Execute MCP Tools**: AI agent selects and executes appropriate MCP tools
6. **Generate Response**: Create natural language response
7. **Store Interaction**: Save audio, transcript, and response to database
8. **Return Response**: Send response back to frontend

```python
@router.post("/voice-command")
async def process_voice_command(
    audio_file: UploadFile = File(...),
    user_id: str = Depends(validate_token)
):
    # 1. Save uploaded audio file
    audio_path = await save_audio_file(audio_file)
    
    # 2. Convert audio to text using speech recognition
    transcript = await speech_recognition_service.recognize_speech(audio_path)
    
    # 3. Process transcript with existing AI agent
    agent_response = await ai_agent.process_message(
        user_message=transcript.text,
        user_id=user_id
    )
    
    # 4. Store voice command and transcript
    voice_command = await voice_service.create_voice_command(
        user_id=user_id,
        audio_file_path=audio_path,
        transcript=transcript.text,
        confidence=transcript.confidence
    )
    
    # 5. Return AI response
    return {
        "response": agent_response.response_text,
        "action_performed": agent_response.action_performed,
        "task_details": agent_response.task_details
    }
```

## Implementation Order

### Logical sequence (e.g., DB models, speech service, API endpoints, frontend integration)

1. **Database Models**: Create SQLModel definitions for voice-related entities
2. **Database Migrations**: Generate and apply database schema changes
3. **Backend Services**: Create services for speech recognition and audio processing
4. **API Endpoints**: Implement FastAPI endpoints for voice command processing
5. **Frontend Components**: Create voice input button and recording indicator
6. **Frontend Integration**: Integrate voice functionality into chat page
7. **Integration Testing**: Test complete flow from voice input to task management

## Cross-cutting Concerns

### Audio file storage, privacy considerations, CORS, env vars

- **Audio File Storage**: Store audio files temporarily, with automated cleanup
- **Privacy**: Encrypt audio files at rest, ensure compliance with privacy regulations
- **CORS Configuration**: Allow requests from frontend domain
- **Environment Variables**:
  - `OPENAI_API_KEY`: API key for OpenAI (existing)
  - `DATABASE_URL`: Database connection string (existing)
  - `JWT_SECRET_KEY`: Secret for JWT token signing (existing)
  - `AUDIO_STORAGE_PATH`: Path for temporary audio file storage
  - `SPEECH_RECOGNITION_PROVIDER`: Provider for speech recognition (e.g., Google, Azure, offline)
- **Security**: Implement rate limiting for voice uploads, validate file types
- **Performance**: Optimize audio processing for speed, implement caching where appropriate
- **Error Handling**: Graceful handling of speech recognition failures

## Testing Strategy

### Automated tests for voice processing and manual tests for recognition accuracy

- **Unit Tests**: Test individual components (voice models, speech service, audio processing)
- **Integration Tests**: Test voice API endpoints and database interactions
- **Accuracy Tests**: Test speech recognition with various accents, background noise levels
- **Manual Tests**:
  - Add task via voice: "Add a task to buy groceries"
  - Complete task via voice: "Mark the meeting as complete"
  - Update task via voice: "Change the due date of the report to Friday"
  - Error handling: Test with unclear audio and verify proper error responses
- **Performance Tests**: Measure audio processing time and API response times
- **Privacy Tests**: Verify audio files are properly secured and cleaned up

## Risks & Mitigations

### e.g., speech recognition accuracy, audio file security, processing delays

- **Speech Recognition Accuracy**:
  - Risk: Low accuracy in noisy environments
  - Mitigation: Implement client-side noise reduction, allow users to confirm transcriptions

- **Audio File Security**:
  - Risk: Unauthorized access to audio recordings
  - Mitigation: Encrypt files at rest, implement proper access controls, auto-delete after processing

- **Processing Delays**:
  - Risk: Slow response times due to audio processing
  - Mitigation: Optimize processing pipeline, implement caching, provide loading indicators

- **Privacy Concerns**:
  - Risk: Users concerned about voice data being stored
  - Mitigation: Clear privacy policy, minimal data retention, user controls

- **Browser Compatibility**:
  - Risk: Voice features not working consistently across browsers
  - Mitigation: Fallback to text input, progressive enhancement approach

## Technical Context

**Language/Version**: Python 3.11, TypeScript/JavaScript for frontend components
**Primary Dependencies**: SpeechRecognition, Web Speech API, FastAPI, SQLModel, Neon Postgres, Better Auth (JWT)
**Storage**: Neon Postgres database with SQLModel ORM, temporary audio file storage
**Testing**: pytest for backend, Jest for frontend components
**Target Platform**: Web application (Next.js frontend with FastAPI backend)
**Project Type**: Web application with frontend and backend components
**Performance Goals**: <5 seconds average response time for voice command processing, >85% speech recognition accuracy in quiet environments
**Constraints**: <500ms p95 response time for API endpoints, stateless architecture for scalability, secure JWT authentication, privacy-compliant audio handling
**Scale/Scope**: Support for 10k+ concurrent users, temporary audio storage, speech recognition capabilities

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

Based on the constitution file, the following requirements must be met:

### Spec-first development
- [x] All changes must be specified before implementation
- [x] Feature specifications exist in `/specs/` directory
- [x] Implementation plan follows the specifications

### Stateless architecture
- [x] All components must be stateless for scalability
- [x] No server-side session state maintained between requests
- [x] Conversation state retrieved from database for each request
- [x] JWT tokens contain user identity and permissions

### Clean, modular code
- [x] Components are well-separated and maintainable
- [x] Clear separation between frontend and backend
- [x] MCP server handles communication between AI agent and application tools

### Traceability via specs and prompt history
- [x] All changes must be tracked
- [x] Prompt History Records (PHRs) created for all significant changes
- [x] Specifications versioned in `/specs/history/`

### Extensibility for future phases
- [x] Architecture must support future enhancements
- [x] MCP tools designed to be extensible
- [x] API endpoints designed to accommodate future features

### No manual code
- [x] All code must be generated via tools, not manually written
- [x] Code generation tools used for boilerplate code
- [x] Templates used for common patterns

### Monorepo with Spec-Kit Plus structure
- [x] Follow the established project structure
- [x] Backend in `/backend/src/` directory
- [x] Frontend in `/frontend/src/` directory
- [x] MCP server in `/mcp/` directory

### Better Auth JWT for user isolation
- [x] Use existing authentication system
- [x] JWT tokens for authentication and authorization
- [x] User data isolated by user_id

### Stateless MCP tools and chat endpoint
- [x] Ensure scalability
- [x] Tools execute statelessly
- [x] Chat endpoint maintains no server state between requests

## Post-Design Constitution Check

After implementing the design, all constitutional requirements continue to be met:

### Spec-first development
- [x] All implementation follows the specifications created in voice commands feature
- [x] API contracts defined in OpenAPI specification
- [x] Data models defined according to specifications

### Stateless architecture
- [x] Backend services remain stateless
- [x] MCP tools execute without maintaining state
- [x] JWT tokens contain all necessary user context

### Clean, modular code
- [x] Clear separation between frontend, backend, and MCP components
- [x] Well-defined interfaces between components
- [x] Reusable components for common functionality

### Traceability
- [x] All design decisions documented in research.md
- [x] Data models documented in data-model.md
- [x] API contracts documented in contracts/openapi.yaml

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
backend/
├── src/
│   ├── models/
│   │   ├── voice_command.py
│   │   ├── audio_transcript.py
│   │   └── voice_session.py
│   ├── services/
│   │   ├── voice_service.py
│   │   ├── speech_recognition_service.py
│   │   └── audio_processing_service.py
│   ├── api/
│   │   └── voice_commands.py
│   └── tools/
│       └── (existing tools remain unchanged)
└── tests/

frontend/
├── src/
│   ├── components/
│   │   ├── VoiceInputButton.tsx
│   │   ├── VoiceRecordingIndicator.tsx
│   │   └── (existing components remain unchanged)
│   ├── pages/
│   │   └── chat.tsx (updated to include voice functionality)
│   └── services/
│       └── (existing services remain unchanged)
└── tests/

mcp/
└── (no changes to MCP server)

nlp/
└── (no changes to AI assistant)
```

**Structure Decision**: Extend the existing web application with voice command functionality while maintaining the clear separation of concerns. The backend handles voice processing, speech recognition, and API endpoints, while the frontend manages voice input capture and user feedback. The existing MCP and AI components remain unchanged, with voice commands being converted to text that flows through the existing processing pipeline.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |