# Database Schema Specification

## Overview

The database schema consists of two primary entities: User and Task. The User entity is managed by Better Auth, while the Task entity contains the core application data with a foreign key relationship to the User.

## SQLModel Models

### User Model (Managed by Better Auth)

Better Auth manages the User model with the following structure:

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY | Unique identifier for the user |
| email | VARCHAR(255) | UNIQUE, NOT NULL | User's email address |
| name | VARCHAR(255) | | User's display name |
| password | VARCHAR(255) | NOT NULL | Hashed password |
| createdAt | TIMESTAMP | NOT NULL | Account creation timestamp |
| updatedAt | TIMESTAMP | | Last update timestamp |
| emailVerified | BOOLEAN | DEFAULT FALSE | Whether email has been verified |
| role | VARCHAR(50) | DEFAULT 'user' | User role for permissions |

### Task Model

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY | Unique identifier for the task |
| title | VARCHAR(255) | NOT NULL | Task title |
| description | TEXT | | Detailed task description |
| completed | BOOLEAN | DEFAULT FALSE | Whether the task is completed |
| priority | VARCHAR(20) | DEFAULT 'medium' | Task priority (low, medium, high) |
| tags | JSONB | | Array of tags associated with the task |
| dueDate | TIMESTAMP | | Date when the task is due |
| userId | UUID | FOREIGN KEY | References the user who owns the task |
| createdAt | TIMESTAMP | NOT NULL | Task creation timestamp |
| updatedAt | TIMESTAMP | | Last update timestamp |

### Foreign Key Constraint

- `tasks.userId` references `users.id` with CASCADE delete behavior

## Indexes

### User Table Indexes
- `idx_users_email`: Index on email column for efficient login lookups
- `idx_users_created_at`: Index on createdAt for chronological queries

### Task Table Indexes
- `idx_tasks_user_id`: Index on userId for efficient user-specific queries
- `idx_tasks_completed`: Index on completed for filtering by status
- `idx_tasks_due_date`: Index on dueDate for deadline-based queries
- `idx_tasks_priority`: Index on priority for priority-based sorting
- `idx_tasks_created_at`: Index on createdAt for chronological ordering
- `idx_tasks_updated_at`: Index on updatedAt for change tracking

## Relationships

### One-to-Many Relationship
- One User can have many Tasks
- Each Task belongs to exactly one User
- When a User is deleted, all their Tasks are also deleted (CASCADE)

## Sample SQL Schema

```sql
-- Users table (managed by Better Auth)
CREATE TABLE users (
    id UUID PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    name VARCHAR(255),
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP NOT NULL,
    updated_at TIMESTAMP,
    email_verified BOOLEAN DEFAULT FALSE,
    role VARCHAR(50) DEFAULT 'user'
);

-- Indexes for users table
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_created_at ON users(created_at);

-- Tasks table
CREATE TABLE tasks (
    id UUID PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    completed BOOLEAN DEFAULT FALSE,
    priority VARCHAR(20) DEFAULT 'medium',
    tags JSONB,
    due_date TIMESTAMP,
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    created_at TIMESTAMP NOT NULL,
    updated_at TIMESTAMP
);

-- Indexes for tasks table
CREATE INDEX idx_tasks_user_id ON tasks(user_id);
CREATE INDEX idx_tasks_completed ON tasks(completed);
CREATE INDEX idx_tasks_due_date ON tasks(due_date);
CREATE INDEX idx_tasks_priority ON tasks(priority);
CREATE INDEX idx_tasks_created_at ON tasks(created_at);
CREATE INDEX idx_tasks_updated_at ON tasks(updated_at);
```

## Data Integrity

### Constraints
- All required fields have NOT NULL constraints
- Email uniqueness is enforced with a unique constraint
- Priority values are restricted to predefined options (low, medium, high)
- Foreign key relationships enforce referential integrity

### Validation
- Task titles must be between 1 and 255 characters
- User emails must follow standard email format (enforced by application layer)
- Dates must be valid timestamps
- User IDs must reference existing users

## Performance Considerations

### Optimizations
- Proper indexing on commonly queried columns
- JSONB for tags to allow efficient querying of tag arrays
- UUID primary keys for distributed systems compatibility
- Efficient foreign key relationships for joins

### Scalability
- Designed to support millions of tasks across many users
- Indexes optimized for common query patterns
- Normalized schema to minimize data duplication