# Quickstart Guide: Voice Commands for AI Todo Chatbot

## Overview
This guide provides a quick introduction to implementing and testing the voice commands feature for the AI Todo Chatbot.

## Prerequisites

### System Requirements
- Node.js 18+ for frontend development
- Python 3.11+ for backend development
- Access to OpenAI API key
- Access to Neon Postgres database
- Modern browser with Web Speech API support (Chrome recommended)

### Environment Setup
1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd todo-app/phase3-ai
   ```

2. Install backend dependencies:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

3. Install frontend dependencies:
   ```bash
   cd ../frontend
   npm install
   ```

### Environment Variables
Create `.env` files in both backend and frontend with the required variables:

Backend (.env):
```env
OPENAI_API_KEY=your_openai_api_key
DATABASE_URL=postgresql://username:password@neon_db_url
JWT_SECRET_KEY=your_jwt_secret
AUDIO_STORAGE_PATH=./audio_files
SPEECH_RECOGNITION_PROVIDER=webapi  # or whisper, google, azure
```

Frontend (.env.local):
```env
NEXT_PUBLIC_BACKEND_URL=http://localhost:8000
```

## Implementation Steps

### 1. Database Setup
Run the database migrations to create voice command related tables:
```bash
cd backend
alembic revision --autogenerate -m "Add voice command models"
alembic upgrade head
```

### 2. Backend Implementation
1. Create the voice command models in `backend/src/models/`
2. Implement the voice services in `backend/src/services/`
3. Create the voice API endpoints in `backend/src/api/`
4. Test the endpoints using the provided test suite

### 3. Frontend Implementation
1. Create the voice input components in `frontend/src/components/`
2. Integrate voice functionality into the chat page
3. Test the UI components using Storybook or similar tools

### 4. Integration Testing
1. Test the complete flow from voice input to task management
2. Verify authentication and authorization work correctly
3. Test error handling for various scenarios

## Testing Scenarios

### Basic Functionality
1. **Voice Task Creation**:
   - Activate voice input
   - Say "Add buy groceries to my tasks"
   - Verify task appears in the list

2. **Voice Task Completion**:
   - Say "Mark buy groceries as done"
   - Verify task status updates

3. **Voice Task Update**:
   - Say "Change the due date of the report to Friday"
   - Verify task details update

### Edge Cases
1. **Noisy Environment**:
   - Test voice recognition with background noise
   - Verify appropriate error handling

2. **Network Failure**:
   - Simulate network issues during upload
   - Verify graceful degradation

3. **Unsupported Browser**:
   - Test on browser without Web Speech API
   - Verify fallback to text input

## API Endpoints

### POST /api/{user_id}/voice-command
Upload an audio file for voice command processing.

Request:
- Headers: Authorization: Bearer {jwt_token}
- Body: multipart/form-data with audio file

Response:
```json
{
  "response": "I've added 'buy groceries' to your tasks.",
  "action_performed": "add_task",
  "task_details": {
    "task_id": "task_67890",
    "title": "buy groceries",
    "status": "pending"
  }
}
```

### GET /api/{user_id}/voice-history
Retrieve history of voice commands for the user.

Response:
```json
{
  "voice_commands": [
    {
      "voice_command_id": "vc_12345",
      "transcript": "Add buy groceries",
      "confidence": 0.92,
      "created_at": "2026-01-25T10:00:00Z"
    }
  ]
}
```

## Troubleshooting

### Common Issues
1. **Voice Recognition Not Working**:
   - Check browser compatibility
   - Verify microphone permissions
   - Ensure SSL is enabled (required for Web Speech API)

2. **Authentication Errors**:
   - Verify JWT token is valid and not expired
   - Check that token is passed in Authorization header

3. **Audio Upload Failures**:
   - Check file size limits
   - Verify server storage space
   - Confirm multipart upload handling

### Debugging Tips
- Enable verbose logging in both frontend and backend
- Use browser developer tools to inspect network requests
- Check server logs for error messages
- Verify database connections and permissions

## Performance Optimization

### Frontend
- Implement debouncing for continuous speech
- Use efficient audio recording techniques
- Optimize UI rendering during voice processing

### Backend
- Implement audio file compression
- Use efficient speech recognition algorithms
- Optimize database queries for voice command history

## Next Steps

1. Complete the full implementation following the tasks in `tasks.md`
2. Conduct thorough testing including accessibility and internationalization
3. Deploy to staging environment for user acceptance testing
4. Monitor performance and user feedback after production release