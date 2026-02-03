# Data Model: Voice Commands for AI Todo Chatbot

## Overview
This document defines the data models for the voice commands feature, including entities, their attributes, relationships, and validation rules.

## Entity: VoiceCommand

### Description
Represents a recorded audio input from a user that will be converted to text for processing by the AI agent.

### Attributes
| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| voice_command_id | UUID | PRIMARY KEY | Unique identifier for the voice command |
| user_id | UUID | FOREIGN KEY (users.user_id) | Reference to the user who made the voice command |
| session_id | UUID | FOREIGN KEY (voice_sessions.session_id) | Reference to the voice session this command belongs to |
| audio_file_path | VARCHAR(500) | NOT NULL | Path to the stored audio file |
| created_at | TIMESTAMP | NOT NULL DEFAULT CURRENT_TIMESTAMP | Timestamp when the voice command was recorded |

### Relationships
- Belongs to: User (user_id → users.user_id)
- Belongs to: VoiceSession (session_id → voice_sessions.session_id)
- Has one: AudioTranscript (via voice_command_id → audio_transcripts.voice_command_id)

### Validation Rules
- User_id must reference an existing user
- Session_id must reference an existing voice session
- Audio_file_path must be a valid path string

## Entity: AudioTranscript

### Description
The text representation of the user's spoken command, linked to the original voice command.

### Attributes
| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| transcript_id | UUID | PRIMARY KEY | Unique identifier for the transcript |
| voice_command_id | UUID | FOREIGN KEY (voice_commands.voice_command_id) | Reference to the voice command this transcript is from |
| transcript_text | TEXT | NOT NULL | The text representation of the spoken command |
| confidence_score | FLOAT | CHECK (confidence_score >= 0 AND confidence_score <= 1) | Confidence score of the speech recognition (0.0 to 1.0) |
| created_at | TIMESTAMP | NOT NULL DEFAULT CURRENT_TIMESTAMP | Timestamp when the transcript was created |

### Relationships
- Belongs to: VoiceCommand (voice_command_id → voice_commands.voice_command_id)

### Validation Rules
- Voice_command_id must reference an existing voice command
- Transcript_text must not be empty
- Confidence_score must be between 0.0 and 1.0

## Entity: VoiceSession

### Description
Represents a session of voice interactions, potentially containing multiple voice commands.

### Attributes
| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| session_id | UUID | PRIMARY KEY | Unique identifier for the voice session |
| user_id | UUID | FOREIGN KEY (users.user_id) | Reference to the user who initiated the session |
| started_at | TIMESTAMP | NOT NULL DEFAULT CURRENT_TIMESTAMP | Timestamp when the session started |
| ended_at | TIMESTAMP | | Timestamp when the session ended (NULL if ongoing) |

### Relationships
- Belongs to: User (user_id → users.user_id)
- Has many: VoiceCommands (session_id → voice_commands.session_id)

### Validation Rules
- User_id must reference an existing user
- Ended_at must be NULL or greater than started_at

## State Transitions

### VoiceSession State Transitions
- `active` → `inactive`: When the user finishes the voice session or after a period of inactivity
- `active` → `terminated`: When the session is explicitly ended by the user

## Indexes

### VoiceCommand Indexes
- `idx_voice_commands_user_id`: Index on user_id for efficient user-specific queries
- `idx_voice_commands_session_id`: Index on session_id for efficient session-specific queries
- `idx_voice_commands_created_at`: Index on created_at for chronological ordering

### AudioTranscript Indexes
- `idx_audio_transcripts_voice_command_id`: Index on voice_command_id for efficient lookup of transcripts
- `idx_audio_transcripts_confidence_score`: Index on confidence_score for filtering by quality

### VoiceSession Indexes
- `idx_voice_sessions_user_id`: Index on user_id for efficient user-specific queries
- `idx_voice_sessions_started_at`: Index on started_at for chronological ordering