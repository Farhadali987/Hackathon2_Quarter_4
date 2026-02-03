# Data Model for Todo App Phase II

## User Entity

### Attributes
- **id**: String (Primary Key, UUID)
  - Unique identifier for the user
  - Auto-generated using UUID
- **email**: String (Unique, Required)
  - User's email address
  - Used for authentication
- **emailVerified**: DateTime (Optional)
  - Timestamp when email was verified
- **name**: String (Optional)
  - User's display name
- **image**: String (Optional)
  - URL to user's profile image
- **createdAt**: DateTime (Required, Default: NOW())
  - When the user account was created
- **updatedAt**: DateTime (Required, Default: NOW())
  - When the user account was last updated

### Relationships
- **tasks**: One-to-Many relationship with Task entity
  - A user can have multiple tasks
  - Tasks are deleted when the user is deleted (CASCADE)

## Task Entity

### Attributes
- **id**: String (Primary Key, UUID)
  - Unique identifier for the task
  - Auto-generated using UUID
- **title**: String (Required, Max: 100 characters)
  - Title of the task (1-100 characters)
- **description**: String (Optional, Max: 500 characters)
  - Optional description of the task
- **completed**: Boolean (Required, Default: FALSE)
  - Whether the task is completed
- **userId**: String (Required, Foreign Key)
  - Reference to the user who owns this task
- **createdAt**: DateTime (Required, Default: NOW())
  - When the task was created
- **updatedAt**: DateTime (Required, Default: NOW())
  - When the task was last updated

### Relationships
- **user**: Many-to-One relationship with User entity
  - A task belongs to one user
  - User reference is deleted when the user is deleted (CASCADE)

## Validation Rules

### User Validation
- Email must be in valid email format
- Email must be unique across all users
- Name (if provided) must be between 1 and 100 characters

### Task Validation
- Title must be between 1 and 100 characters
- Description (if provided) must be between 1 and 500 characters
- Completed status must be a boolean value
- Task must be associated with a valid user

## State Transitions

### Task State Transitions
- **Pending to Completed**: When user marks task as complete
- **Completed to Pending**: When user marks task as incomplete

## Indexes

### User Indexes
- `idx_users_email`: Index on email column for fast lookups during authentication
- `idx_users_created_at`: Index on createdAt for sorting and filtering by creation date

### Task Indexes
- `idx_tasks_user_id`: Index on userId for efficient retrieval of tasks by user
- `idx_tasks_completed`: Index on completed for filtering completed/incomplete tasks
- `idx_tasks_user_completed`: Composite index on (userId, completed) for efficient queries filtering by both user and completion status
- `idx_tasks_created_at`: Index on createdAt for sorting tasks by creation date
- `idx_tasks_updated_at`: Index on updatedAt for tracking recent changes