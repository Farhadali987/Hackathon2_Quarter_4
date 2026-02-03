# Data Model: Phase II Web Application

## Entities

### User (Managed by Better Auth)
- **id**: UUID (Primary Key)
  - Type: String (UUID format)
  - Constraints: Required, Unique
  - Description: Unique identifier for the user

- **email**: String
  - Type: String (Email format)
  - Constraints: Required, Unique
  - Description: User's email address for authentication

- **name**: String
  - Type: String
  - Constraints: Optional
  - Description: User's display name

- **password**: String
  - Type: String (Hashed)
  - Constraints: Required
  - Description: User's hashed password

- **createdAt**: DateTime
  - Type: Date/Time
  - Constraints: Required
  - Description: Timestamp of account creation

- **updatedAt**: DateTime
  - Type: Date/Time
  - Constraints: Optional
  - Description: Timestamp of last account update

- **emailVerified**: Boolean
  - Type: Boolean
  - Constraints: Optional, Default: false
  - Description: Whether the user's email has been verified

- **role**: String
  - Type: String
  - Constraints: Optional, Default: 'user'
  - Description: User's role for permissions

### Task
- **id**: UUID (Primary Key)
  - Type: String (UUID format)
  - Constraints: Required, Unique
  - Description: Unique identifier for the task

- **title**: String
  - Type: String
  - Constraints: Required, Max length: 255
  - Description: Task title or subject

- **description**: String
  - Type: String (Text)
  - Constraints: Optional
  - Description: Detailed description of the task

- **completed**: Boolean
  - Type: Boolean
  - Constraints: Optional, Default: false
  - Description: Whether the task has been completed

- **priority**: String
  - Type: String (Enum: 'low', 'medium', 'high')
  - Constraints: Optional, Default: 'medium'
  - Description: Priority level of the task

- **tags**: JSON
  - Type: JSON Array of Strings
  - Constraints: Optional
  - Description: Array of tags associated with the task

- **dueDate**: DateTime
  - Type: Date/Time
  - Constraints: Optional
  - Description: Date when the task is due

- **userId**: UUID (Foreign Key)
  - Type: String (UUID format)
  - Constraints: Required, References User.id
  - Description: ID of the user who owns the task

- **createdAt**: DateTime
  - Type: Date/Time
  - Constraints: Required
  - Description: Timestamp of task creation

- **updatedAt**: DateTime
  - Type: Date/Time
  - Constraints: Optional
  - Description: Timestamp of last task update

## Relationships

### One-to-Many Relationship
- One User can have many Tasks
- Each Task belongs to exactly one User
- When a User is deleted, all their Tasks are also deleted (CASCADE)

## Validation Rules

### Task Validation
- Title must be between 1 and 255 characters
- Priority must be one of: 'low', 'medium', 'high'
- Due date must be a valid date if provided
- User ID must reference an existing user

### User Validation (Managed by Better Auth)
- Email must follow standard email format
- Password must meet minimum complexity requirements
- Email must be unique across all users

## Indexes

### User Table Indexes
- idx_users_email: Index on email column for efficient login lookups
- idx_users_created_at: Index on createdAt for chronological queries

### Task Table Indexes
- idx_tasks_user_id: Index on userId for efficient user-specific queries
- idx_tasks_completed: Index on completed for filtering by status
- idx_tasks_due_date: Index on dueDate for deadline-based queries
- idx_tasks_priority: Index on priority for priority-based sorting
- idx_tasks_created_at: Index on createdAt for chronological ordering
- idx_tasks_updated_at: Index on updatedAt for change tracking

## State Transitions

### Task State Transitions
- Active (completed: false) ↔ Completed (completed: true)
  - Trigger: User toggles completion status via PATCH /api/tasks/:id/toggle
  - Validation: User must be authenticated and own the task

## API Access Patterns

### Common Queries
1. Get all tasks for a user: Filter by userId
2. Filter tasks by completion status: Filter by completed field
3. Sort tasks by due date: Order by dueDate
4. Sort tasks by priority: Order by priority field
5. Search tasks by title/description: Text search on title and description