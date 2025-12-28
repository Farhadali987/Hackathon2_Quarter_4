# Todo Application Database Specification

## Overview

This document specifies the database schema for the Todo Application. The system uses Neon PostgreSQL as the primary database with potential caching layers (Redis) and event streaming (Kafka) in later phases.

## Database Technologies

### Primary Database
- **Database**: Neon PostgreSQL (PostgreSQL 14+)
- **ORM**: SQLModel (SQLAlchemy + Pydantic)
- **Connection Pooling**: Built-in Neon connection pooling

### Secondary Systems
- **Caching**: Redis (optional, for performance)
- **Event Storage**: Apache Kafka (Phase V+)

## Database Schema

### Users Table

**Table Name**: `users`

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY, NOT NULL, DEFAULT gen_random_uuid() | Unique identifier for the user |
| email | VARCHAR(255) | NOT NULL, UNIQUE, INDEX | User's email address |
| name | VARCHAR(255) | NOT NULL | User's full name |
| password_hash | VARCHAR(255) | NOT NULL | BCrypt hash of user's password |
| role | VARCHAR(50) | NOT NULL, DEFAULT 'user' | User's role (user, admin) |
| created_at | TIMESTAMP | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Account creation timestamp |
| updated_at | TIMESTAMP | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Last update timestamp |
| last_login_at | TIMESTAMP | NULLABLE | Last login timestamp |

**Indexes**:
- `idx_users_email`: B-tree index on email for fast lookups
- `idx_users_created_at`: B-tree index on created_at for sorting

**Triggers**:
- `trg_users_updated_at`: Automatically updates `updated_at` on row modifications

### Todos Table

**Table Name**: `todos`

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY, NOT NULL, DEFAULT gen_random_uuid() | Unique identifier for the todo |
| title | VARCHAR(255) | NOT NULL | Title of the todo (max 255 chars) |
| description | TEXT | NULLABLE | Detailed description of the todo |
| status | VARCHAR(50) | NOT NULL, DEFAULT 'pending' | Status of the todo (pending, in-progress, completed) |
| priority | VARCHAR(50) | NOT NULL, DEFAULT 'medium' | Priority level (low, medium, high, urgent) |
| due_date | TIMESTAMP | NULLABLE | Due date/time for the todo |
| completed_at | TIMESTAMP | NULLABLE | Timestamp when todo was marked completed |
| created_at | TIMESTAMP | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Creation timestamp |
| updated_at | TIMESTAMP | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Last update timestamp |
| user_id | UUID | NOT NULL, FOREIGN KEY | Reference to owner user |
| metadata | JSONB | NULLABLE | Additional metadata as JSON |

**Indexes**:
- `idx_todos_user_id`: B-tree index on user_id for user-specific queries
- `idx_todos_status`: B-tree index on status for filtering
- `idx_todos_priority`: B-tree index on priority for sorting
- `idx_todos_due_date`: B-tree index on due_date for date-based queries
- `idx_todos_created_at`: B-tree index on created_at for chronological sorting
- `idx_todos_updated_at`: B-tree index on updated_at for change tracking

**Foreign Keys**:
- `fk_todos_user_id` → `users.id` with CASCADE delete

**Triggers**:
- `trg_todos_updated_at`: Automatically updates `updated_at` on row modifications
- `trg_todos_completed_at`: Automatically sets `completed_at` when status changes to 'completed'

### Todo Tags Table (Many-to-Many Junction)

**Table Name**: `todo_tags`

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY, NOT NULL, DEFAULT gen_random_uuid() | Unique identifier for the tag association |
| todo_id | UUID | NOT NULL, FOREIGN KEY | Reference to the todo |
| tag_name | VARCHAR(50) | NOT NULL | Name of the tag (max 50 chars) |
| created_at | TIMESTAMP | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Creation timestamp |

**Indexes**:
- `idx_todo_tags_todo_id`: B-tree index on todo_id for todo-specific queries
- `idx_todo_tags_tag_name`: B-tree index on tag_name for tag-based searches

**Foreign Keys**:
- `fk_todo_tags_todo_id` → `todos.id` with CASCADE delete

**Constraints**:
- `uc_todo_tag`: Unique constraint on (todo_id, tag_name) to prevent duplicate tags on same todo

### Sessions Table (Authentication)

**Table Name**: `sessions`

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY, NOT NULL, DEFAULT gen_random_uuid() | Unique session identifier |
| user_id | UUID | NOT NULL, FOREIGN KEY | Reference to the user |
| jwt_token_hash | VARCHAR(255) | NOT NULL | Hash of the JWT token |
| expires_at | TIMESTAMP | NOT NULL | Session expiration timestamp |
| created_at | TIMESTAMP | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Session creation timestamp |
| last_accessed_at | TIMESTAMP | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Last access timestamp |

**Indexes**:
- `idx_sessions_user_id`: B-tree index on user_id for user-specific sessions
- `idx_sessions_expires_at`: B-tree index on expires_at for cleanup queries
- `idx_sessions_token_hash`: B-tree index on jwt_token_hash for token validation

**Foreign Keys**:
- `fk_sessions_user_id` → `users.id` with CASCADE delete

**Triggers**:
- `trg_sessions_last_accessed_at`: Automatically updates `last_accessed_at` on access

### Events Table (Phase V+)

**Table Name**: `events`

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY, NOT NULL, DEFAULT gen_random_uuid() | Unique event identifier |
| event_type | VARCHAR(100) | NOT NULL, INDEX | Type of event (e.g., 'todo.created', 'todo.updated') |
| payload | JSONB | NOT NULL | Event data payload in JSON format |
| user_id | UUID | NULLABLE, FOREIGN KEY | Reference to user associated with event |
| source_service | VARCHAR(100) | NOT NULL | Name of the service that generated the event |
| timestamp | TIMESTAMP | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Event timestamp |
| correlation_id | UUID | NULLABLE, INDEX | ID for tracking related events |

**Indexes**:
- `idx_events_type`: B-tree index on event_type for filtering
- `idx_events_user_id`: B-tree index on user_id for user-specific events
- `idx_events_timestamp`: B-tree index on timestamp for chronological queries
- `idx_events_correlation_id`: B-tree index on correlation_id for event tracing

**Foreign Keys**:
- `fk_events_user_id` → `users.id` (optional, not cascaded)

## Database Relationships

### Entity Relationship Diagram (ERD) Description

1. **Users → Todos**: One-to-Many
   - One user can have many todos
   - Todos are deleted when user is deleted (CASCADE)

2. **Todos → TodoTags**: One-to-Many
   - One todo can have many tags
   - Tags are deleted when todo is deleted (CASCADE)

3. **Users → Sessions**: One-to-Many
   - One user can have many sessions
   - Sessions are deleted when user is deleted (CASCADE)

4. **Users → Events**: One-to-Many (optional)
   - Events may or may not be associated with a user

## Database Indexing Strategy

### Primary Indexes
- All primary keys are automatically indexed
- Foreign key columns are indexed for join performance

### Query-Optimized Indexes
- User-specific queries: `idx_todos_user_id`
- Status filtering: `idx_todos_status`
- Priority sorting: `idx_todos_priority`
- Date-based queries: `idx_todos_due_date`
- Chronological sorting: `idx_todos_created_at`, `idx_todos_updated_at`

### Search Indexes
- Full-text search: Consider adding GIN index on title + description for search operations
- Tag-based search: `idx_todo_tags_tag_name`

## Data Types and Constraints

### Custom Types
If needed, the following custom ENUM types should be created:

```sql
CREATE TYPE todo_status AS ENUM ('pending', 'in-progress', 'completed');
CREATE TYPE todo_priority AS ENUM ('low', 'medium', 'high', 'urgent');
CREATE TYPE user_role AS ENUM ('user', 'admin');
```

### Check Constraints
- Users table: Email format validation (using PostgreSQL's regex capabilities)
- Todos table: Due date in the future validation (optional)
- Todos table: Priority value validation

## Database Migration Strategy

### Initial Schema
```sql
-- Create extension for UUID generation
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Create tables in dependency order
CREATE TABLE users (...);
CREATE TABLE todos (...);
CREATE TABLE todo_tags (...);
CREATE TABLE sessions (...);
-- In Phase V: CREATE TABLE events (...);
```

### Migration Procedures
1. Use Alembic (with SQLModel support) for schema migrations
2. Each migration should have both upgrade and downgrade procedures
3. Preserve data integrity during migrations
4. Test migrations on staging before production

## Performance Considerations

### Connection Management
- Use connection pooling (handled by Neon)
- Implement proper connection timeout settings
- Monitor active connections to avoid exhaustion

### Query Optimization
- Use parameterized queries to prevent SQL injection
- Implement proper indexing strategy
- Consider read replicas for read-heavy operations
- Use pagination for list operations

### Caching Strategy
- Cache frequently accessed data (with Redis)
- Cache authentication tokens
- Invalidate cache when data is modified
- Consider caching calculated fields

## Security Considerations

### Data Encryption
- Data at rest: Handled by Neon PostgreSQL
- Data in transit: Enforced via SSL/TLS connections
- Sensitive data: Passwords hashed with BCrypt, tokens stored as hashes

### Access Control
- Row-level security: Users can only access their own data
- Parameterized queries: Prevent SQL injection
- Role-based access: Different DB users for different application components

### Audit Trail
- Timestamps: All tables have created_at and updated_at
- In Phase V: Events table for comprehensive audit trail

## Database Backup and Recovery

### Backup Strategy
- Automated daily backups via Neon
- Point-in-time recovery capability
- Backup retention policy: 7 days standard, 30 days for monthly

### Recovery Procedures
- Document recovery procedures for different scenarios
- Test recovery process regularly
- Implement monitoring for backup success

## Monitoring and Observability

### Database Metrics
- Query performance: Average, slow query logs
- Connection metrics: Active, idle, waiting connections
- Storage usage: Growing trend analysis
- Error rates: Failed queries, connection errors

### Logging
- Slow query logging for performance analysis
- Error logging for troubleshooting
- Connection logging for security monitoring

## Scalability Considerations

### Horizontal Scaling
- Read replicas for read-heavy operations
- Connection pooling to manage high concurrency
- Sharding strategy for very large datasets (future consideration)

### Vertical Scaling
- Adjust compute and memory resources based on load
- Monitor performance metrics to identify scaling needs
- Implement proper resource limits in Kubernetes