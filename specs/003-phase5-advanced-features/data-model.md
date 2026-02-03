# Data Model: Phase 5 Advanced Features

## Overview
This document defines the data models for the Physical AI & Humanoid Robotics textbook platform, including user management, textbook content, chat sessions, and personalization features.

## Entity Models

### User
- **id**: UUID (Primary Key)
- **email**: String (Unique, Required)
- **name**: String (Required)
- **password_hash**: String (Required, for registered users)
- **auth_method**: String (Enum: "email", "oauth", "guest", Required)
- **language_preference**: String (Default: "en")
- **difficulty_preference**: String (Enum: "beginner", "intermediate", "advanced", Default: "intermediate")
- **created_at**: DateTime (Auto-generated)
- **updated_at**: DateTime (Auto-generated)
- **last_login_at**: DateTime (Nullable)
- **is_active**: Boolean (Default: true)

### TextbookContent
- **id**: UUID (Primary Key)
- **title**: String (Required)
- **content**: Text (Required)
- **language**: String (Required, Default: "en")
- **chapter_number**: Integer (Required)
- **section_number**: String (Required, e.g., "1.1", "2.3.1")
- **difficulty_level**: String (Enum: "beginner", "intermediate", "advanced", Required)
- **content_type**: String (Enum: "text", "code", "diagram", "example", "exercise", Required)
- **prerequisite_ids**: List[UUID] (List of related content IDs)
- **embedding_vector**: List[float] (Vector representation for RAG search)
- **created_at**: DateTime (Auto-generated)
- **updated_at**: DateTime (Auto-generated)
- **version**: String (Default: "1.0")

### ChatSession
- **id**: UUID (Primary Key)
- **user_id**: UUID (Foreign Key to User)
- **title**: String (Generated from first query, Required)
- **created_at**: DateTime (Auto-generated)
- **updated_at**: DateTime (Auto-generated)
- **is_active**: Boolean (Default: true)

### ChatMessage
- **id**: UUID (Primary Key)
- **session_id**: UUID (Foreign Key to ChatSession)
- **user_id**: UUID (Foreign Key to User)
- **role**: String (Enum: "user", "assistant", Required)
- **content**: Text (Required)
- **created_at**: DateTime (Auto-generated)
- **token_count**: Integer (Number of tokens in message)
- **sources**: List[JSON] (Sources referenced in response)

### Translation
- **id**: UUID (Primary Key)
- **content_id**: UUID (Foreign Key to TextbookContent)
- **language**: String (Required)
- **translated_title**: String (Required)
- **translated_content**: Text (Required)
- **status**: String (Enum: "pending", "in_progress", "completed", "review_needed", Default: "pending")
- **created_at**: DateTime (Auto-generated)
- **updated_at**: DateTime (Auto-generated)
- **reviewed_by**: UUID (Foreign Key to User, Nullable)

### UserProgress
- **id**: UUID (Primary Key)
- **user_id**: UUID (Foreign Key to User)
- **content_id**: UUID (Foreign Key to TextbookContent)
- **status**: String (Enum: "not_started", "in_progress", "completed", Default: "not_started")
- **completion_percentage**: Float (Default: 0.0)
- **last_accessed_at**: DateTime (Auto-generated)
- **completed_at**: DateTime (Nullable)
- **time_spent_seconds**: Integer (Default: 0)

## Relationships

### User -> ChatSession
- One-to-Many (User can have multiple chat sessions)

### ChatSession -> ChatMessage
- One-to-Many (Session contains multiple messages)

### User -> UserProgress
- One-to-Many (User has progress for multiple content items)

### TextbookContent -> UserProgress
- One-to-Many (Content can have progress records for multiple users)

### TextbookContent -> Translation
- One-to-Many (Content can have translations in multiple languages)

### TextbookContent -> TextbookContent (Self-referencing)
- Many-to-Many through prerequisite_ids (Content has prerequisites)

## Validation Rules

### User
- Email must be valid email format
- Name must be 1-100 characters
- Language preference must be in supported languages list
- Difficulty preference must be one of allowed values

### TextbookContent
- Title must be 1-200 characters
- Content must not be empty
- Chapter and section numbers must form valid hierarchy
- Difficulty level must match content complexity
- Embedding vector must be of appropriate dimension for the vector database

### ChatSession
- Title must be 1-100 characters
- Cannot have more than one active session per user

### ChatMessage
- Content must not be empty
- Role must be either "user" or "assistant"
- Token count must be non-negative

### Translation
- Language must be different from original content language
- Status transitions must follow defined workflow
- Translated content must maintain technical accuracy

### UserProgress
- Status must be one of allowed values
- Completion percentage must be between 0.0 and 100.0
- Completed_at must be set when status is "completed"

## State Transitions

### Translation Status
- `pending` -> `in_progress` (when translation job starts)
- `in_progress` -> `completed` (when translation is finished)
- `in_progress` -> `review_needed` (when quality check fails)
- `review_needed` -> `completed` (after manual review)

### UserProgress Status
- `not_started` -> `in_progress` (when user starts engaging with content)
- `in_progress` -> `completed` (when user completes the content)
- `completed` -> `in_progress` (if user revisits content)