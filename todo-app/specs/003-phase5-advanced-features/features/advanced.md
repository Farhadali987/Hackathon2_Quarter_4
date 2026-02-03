# Phase V: Advanced Task Management Features

**Feature Branch**: `003-phase5-advanced-features`
**Created**: 2026-01-11
**Status**: Feature Specification

## Overview

This specification defines the advanced task management features that extend the basic CRUD operations from Phase III. These features enable users to organize, prioritize, schedule, and manage tasks with enterprise-grade capabilities.

## User Scenarios & Testing

### User Story 1 - Recurring Tasks (Priority: P1) 🎯 MVP

Users need to create tasks that repeat on a regular schedule (daily standup, weekly reports, monthly reviews) without manually creating each instance.

**Why this priority**: Recurring tasks are fundamental to productivity workflows. This is the most requested feature and provides immediate value.

**Independent Test**: User can create a recurring task with a schedule, and the system automatically generates new task instances at the specified intervals.

**Acceptance Scenarios**:

1. **Given** a user is creating a new task, **When** they select "Daily" recurrence and set start date to today, **Then** the system creates the first task instance immediately and schedules future instances for each subsequent day
2. **Given** a user has a weekly recurring task, **When** they complete the current instance, **Then** the system marks it complete and the next week's instance remains pending
3. **Given** a user has a monthly recurring task on the 15th, **When** the 15th arrives, **Then** the system generates a new task instance at midnight UTC
4. **Given** a user wants to stop a recurring task, **When** they delete the recurring pattern, **Then** the system cancels future instances but keeps completed historical instances
5. **Given** a user edits a recurring task, **When** they choose "Update all future instances", **Then** the system applies changes to all pending instances but not completed ones

---

### User Story 2 - Task Priorities (Priority: P1) 🎯 MVP

Users need to prioritize tasks to focus on what matters most and manage their workload effectively.

**Why this priority**: Priority management is essential for productivity. Users need to distinguish urgent tasks from routine ones.

**Independent Test**: User can assign priorities to tasks and filter/sort by priority to see their most important work first.

**Acceptance Scenarios**:

1. **Given** a user is creating a task, **When** they select "Urgent" priority, **Then** the task is marked with urgent priority and appears at the top of priority-sorted lists
2. **Given** a user has multiple tasks, **When** they filter by "High" priority, **Then** only high-priority tasks are displayed
3. **Given** a user views their task list, **When** they sort by priority, **Then** tasks are ordered: Urgent → High → Medium → Low → No Priority
4. **Given** a user has an urgent task, **When** they change it to low priority, **Then** the task moves to the bottom of priority-sorted lists
5. **Given** a user creates a task without setting priority, **When** they view the task, **Then** it shows as "No Priority" and appears after all prioritized tasks

---

### User Story 3 - Due Dates and Deadlines (Priority: P1) 🎯 MVP

Users need to set deadlines for tasks and receive reminders to ensure timely completion.

**Why this priority**: Time management is critical. Due dates help users plan and avoid missing deadlines.

**Independent Test**: User can set a due date on a task and receive a reminder notification before the deadline.

**Acceptance Scenarios**:

1. **Given** a user is creating a task, **When** they set a due date for tomorrow at 5 PM, **Then** the task shows the due date and a reminder is scheduled for 1 hour before
2. **Given** a user has a task due today, **When** they view their task list, **Then** the task is highlighted as "Due Today"
3. **Given** a user has an overdue task, **When** they view their task list, **Then** the task is marked as "Overdue" in red
4. **Given** a user receives a reminder notification, **When** they click it, **Then** they are taken directly to the task details
5. **Given** a user completes a task before the due date, **When** the due date arrives, **Then** no reminder is sent (reminder is cancelled)

---

### User Story 4 - Tag System (Priority: P2)

Users need to organize tasks with flexible categorization using tags (e.g., #work, #personal, #urgent, #project-alpha).

**Why this priority**: Tags provide flexible organization beyond rigid categories. Users can apply multiple tags and create custom workflows.

**Independent Test**: User can create tags, apply multiple tags to tasks, and filter tasks by tags.

**Acceptance Scenarios**:

1. **Given** a user is creating a task, **When** they type "#work #urgent" in the tags field, **Then** both tags are applied and displayed as colored badges
2. **Given** a user has tasks with various tags, **When** they filter by "#work", **Then** only tasks with the #work tag are displayed
3. **Given** a user wants to see all available tags, **When** they open the tag selector, **Then** they see a list of all previously used tags with usage counts
4. **Given** a user has a task with multiple tags, **When** they remove one tag, **Then** the task still appears in filters for the remaining tags
5. **Given** a user creates a new tag, **When** they assign it a color, **Then** all tasks with that tag display the badge in the chosen color

---

### User Story 5 - Advanced Search and Filters (Priority: P2)

Users need to quickly find specific tasks among hundreds using powerful search and filtering capabilities.

**Why this priority**: As task lists grow, finding specific tasks becomes difficult. Advanced search is essential for productivity at scale.

**Independent Test**: User can search for tasks using keywords, filters, and combinations to find exactly what they need.

**Acceptance Scenarios**:

1. **Given** a user has 100+ tasks, **When** they search for "meeting", **Then** all tasks with "meeting" in title or description are displayed
2. **Given** a user wants to find urgent work tasks, **When** they apply filters: Priority=Urgent AND Tag=#work, **Then** only tasks matching both criteria are shown
3. **Given** a user searches for tasks, **When** they sort results by due date, **Then** tasks are ordered from soonest to latest deadline
4. **Given** a user wants to find overdue tasks, **When** they use the "Overdue" quick filter, **Then** all tasks past their due date are displayed
5. **Given** a user searches with multiple keywords, **When** they type "project alpha meeting", **Then** tasks containing all three words are ranked highest

---

### User Story 6 - Smart Reminders (Priority: P3)

Users need intelligent reminders that adapt to their schedule and preferences (e.g., remind me 1 hour before, remind me when I'm at work).

**Why this priority**: Basic reminders are covered in P1. Smart reminders add convenience but aren't essential for MVP.

**Independent Test**: User can configure custom reminder rules and receive notifications at the right time.

**Acceptance Scenarios**:

1. **Given** a user sets a task due at 3 PM, **When** they configure "Remind me 2 hours before", **Then** they receive a notification at 1 PM
2. **Given** a user has multiple reminder preferences, **When** they set default reminder time to "1 day before", **Then** all new tasks with due dates automatically get reminders 1 day before
3. **Given** a user wants multiple reminders, **When** they add reminders for "1 week before" and "1 day before", **Then** they receive both notifications at the specified times
4. **Given** a user snoozes a reminder, **When** they select "Remind me in 30 minutes", **Then** the reminder reappears after 30 minutes
5. **Given** a user completes a task, **When** there are pending reminders, **Then** all reminders for that task are automatically cancelled

---

### Edge Cases

- **Recurring task on invalid dates**: What happens when a monthly recurring task is set for the 31st, but the month only has 30 days? (System creates task on the last day of the month)
- **Timezone handling**: How are due dates and reminders handled across timezones? (All times stored in UTC, displayed in user's local timezone)
- **Concurrent updates**: What happens when two users edit the same task simultaneously? (Last write wins, with conflict detection and user notification)
- **Tag limits**: Is there a maximum number of tags per task? (Yes, 10 tags per task to prevent abuse)
- **Search performance**: How does search perform with 10,000+ tasks? (Full-text search with PostgreSQL tsvector, indexed for performance)
- **Reminder delivery failures**: What happens if a reminder notification fails to send? (Retry 3 times with exponential backoff, log failure for manual review)
- **Recurring task deletion**: What happens to future instances when a recurring task is deleted? (User chooses: delete all future instances OR stop recurrence but keep existing instances)

## Requirements

### Functional Requirements

#### Recurring Tasks

- **FR-001**: System MUST support daily, weekly, monthly, and custom interval recurring patterns
- **FR-002**: System MUST generate new task instances automatically based on the recurring schedule
- **FR-003**: System MUST allow users to edit individual instances or all future instances of a recurring task
- **FR-004**: System MUST allow users to stop recurrence while preserving historical instances
- **FR-005**: System MUST handle edge cases like month-end dates (e.g., 31st in months with 30 days)
- **FR-006**: System MUST support recurring task patterns: every N days/weeks/months, specific days of week, specific day of month
- **FR-007**: System MUST allow users to set start date and optional end date for recurring tasks

#### Task Priorities

- **FR-008**: System MUST support four priority levels: Low, Medium, High, Urgent
- **FR-009**: System MUST allow tasks to have no priority (default state)
- **FR-010**: System MUST allow users to change task priority at any time
- **FR-011**: System MUST support filtering tasks by priority level
- **FR-012**: System MUST support sorting tasks by priority (Urgent → High → Medium → Low → None)
- **FR-013**: System MUST visually distinguish priority levels with colors or icons

#### Due Dates and Reminders

- **FR-014**: System MUST allow users to set due dates with date and time
- **FR-015**: System MUST automatically schedule reminders based on due dates (default: 1 hour before)
- **FR-016**: System MUST allow users to customize reminder timing (e.g., 1 day before, 2 hours before)
- **FR-017**: System MUST support multiple reminders per task
- **FR-018**: System MUST mark tasks as "Due Today", "Due Soon", or "Overdue" based on current time
- **FR-019**: System MUST cancel reminders when tasks are completed or deleted
- **FR-020**: System MUST allow users to snooze reminders for a specified duration
- **FR-021**: System MUST store all times in UTC and display in user's local timezone

#### Tag System

- **FR-022**: System MUST allow users to create custom tags with names and colors
- **FR-023**: System MUST support applying multiple tags to a single task (max 10 tags)
- **FR-024**: System MUST support filtering tasks by one or more tags
- **FR-025**: System MUST display tag usage statistics (number of tasks per tag)
- **FR-026**: System MUST support tag autocomplete based on previously used tags
- **FR-027**: System MUST allow users to rename or delete tags (with confirmation)
- **FR-028**: System MUST support tag colors for visual organization

#### Advanced Search and Filters

- **FR-029**: System MUST support full-text search across task titles and descriptions
- **FR-030**: System MUST support filtering by: status, priority, tags, due date range, creation date
- **FR-031**: System MUST support combining multiple filters with AND logic
- **FR-032**: System MUST support sorting by: priority, due date, creation date, title
- **FR-033**: System MUST provide quick filters: "Due Today", "Overdue", "Completed", "No Due Date"
- **FR-034**: System MUST highlight search terms in results
- **FR-035**: System MUST support pagination for large result sets (50 tasks per page)
- **FR-036**: System MUST return search results within 200ms for datasets up to 10,000 tasks

### Key Entities

#### Task (Extended)

**Attributes**:
- `id`: UUID (primary key)
- `user_id`: UUID (foreign key)
- `title`: String (max 500 characters)
- `description`: Text (optional)
- `status`: Enum (pending, in_progress, completed, cancelled)
- `priority`: Enum (none, low, medium, high, urgent) - **NEW**
- `due_date`: Timestamp (optional) - **NEW**
- `tags`: Array of Tag IDs - **NEW**
- `recurring_pattern`: JSON (optional) - **NEW**
- `parent_recurring_id`: UUID (optional, links to parent recurring task) - **NEW**
- `completed_at`: Timestamp (optional)
- `created_at`: Timestamp
- `updated_at`: Timestamp

**Relationships**:
- Belongs to User
- Has many Tags (many-to-many)
- Has many Reminders
- Has many RecurringInstances (if recurring)

#### RecurringPattern

**Attributes**:
- `frequency`: Enum (daily, weekly, monthly, custom)
- `interval`: Integer (e.g., every 2 weeks)
- `days_of_week`: Array of integers (0-6, for weekly patterns)
- `day_of_month`: Integer (1-31, for monthly patterns)
- `start_date`: Date
- `end_date`: Date (optional)
- `timezone`: String (IANA timezone)

#### Tag

**Attributes**:
- `id`: UUID (primary key)
- `user_id`: UUID (foreign key)
- `name`: String (max 50 characters, unique per user)
- `color`: String (hex color code)
- `created_at`: Timestamp

**Relationships**:
- Belongs to User
- Has many Tasks (many-to-many)

#### Reminder

**Attributes**:
- `id`: UUID (primary key)
- `task_id`: UUID (foreign key)
- `user_id`: UUID (foreign key)
- `remind_at`: Timestamp
- `status`: Enum (pending, sent, cancelled, snoozed)
- `snooze_until`: Timestamp (optional)
- `created_at`: Timestamp

**Relationships**:
- Belongs to Task
- Belongs to User

## Success Criteria

### Measurable Outcomes

- **SC-001**: Users can create a recurring task and see the first instance generated within 1 second
- **SC-002**: Users can filter 10,000 tasks by priority and see results within 200ms
- **SC-003**: Users receive reminder notifications within 30 seconds of the scheduled time
- **SC-004**: Users can search across 10,000 tasks and see results within 200ms
- **SC-005**: 95% of recurring task instances are generated within 1 minute of their scheduled time
- **SC-006**: Users can apply up to 10 tags to a task without performance degradation
- **SC-007**: Tag autocomplete suggestions appear within 100ms of typing
- **SC-008**: System handles 1000 concurrent users creating/updating tasks without errors
- **SC-009**: Overdue tasks are marked as such within 1 minute of passing their due date
- **SC-010**: Users can complete a task and see reminders cancelled within 5 seconds

### User Experience Outcomes

- **SC-011**: 90% of users successfully create a recurring task on first attempt
- **SC-012**: Users can find a specific task using search in under 10 seconds
- **SC-013**: Users report improved task organization after using tags (survey metric)
- **SC-014**: 80% of users set priorities on their tasks within first week of use
- **SC-015**: Users complete tasks on time 20% more often after enabling reminders

## Data Models

### Task Extended Schema

```typescript
interface Task {
  id: string;
  user_id: string;
  title: string;
  description?: string;
  status: 'pending' | 'in_progress' | 'completed' | 'cancelled';
  priority?: 'low' | 'medium' | 'high' | 'urgent';
  due_date?: string; // ISO 8601 timestamp
  tags: string[]; // Array of tag IDs
  recurring_pattern?: RecurringPattern;
  parent_recurring_id?: string;
  completed_at?: string;
  created_at: string;
  updated_at: string;
}

interface RecurringPattern {
  frequency: 'daily' | 'weekly' | 'monthly' | 'custom';
  interval: number; // e.g., 2 for "every 2 weeks"
  days_of_week?: number[]; // [0-6] for weekly patterns
  day_of_month?: number; // [1-31] for monthly patterns
  start_date: string; // ISO 8601 date
  end_date?: string; // ISO 8601 date
  timezone: string; // IANA timezone (e.g., "America/New_York")
}

interface Tag {
  id: string;
  user_id: string;
  name: string;
  color: string; // Hex color code
  task_count: number; // Computed field
  created_at: string;
}

interface Reminder {
  id: string;
  task_id: string;
  user_id: string;
  remind_at: string; // ISO 8601 timestamp
  status: 'pending' | 'sent' | 'cancelled' | 'snoozed';
  snooze_until?: string;
  created_at: string;
}
```

### Database Indexes

```sql
-- Task indexes
CREATE INDEX idx_tasks_user_priority ON tasks(user_id, priority);
CREATE INDEX idx_tasks_user_due_date ON tasks(user_id, due_date);
CREATE INDEX idx_tasks_user_status ON tasks(user_id, status);
CREATE INDEX idx_tasks_recurring ON tasks(parent_recurring_id) WHERE parent_recurring_id IS NOT NULL;

-- Tag indexes
CREATE INDEX idx_tags_user ON tags(user_id);
CREATE UNIQUE INDEX idx_tags_user_name ON tags(user_id, name);

-- Task-Tag junction table
CREATE INDEX idx_task_tags_task ON task_tags(task_id);
CREATE INDEX idx_task_tags_tag ON task_tags(tag_id);

-- Reminder indexes
CREATE INDEX idx_reminders_task ON reminders(task_id);
CREATE INDEX idx_reminders_user_status ON reminders(user_id, status);
CREATE INDEX idx_reminders_remind_at ON reminders(remind_at) WHERE status = 'pending';

-- Full-text search
CREATE INDEX idx_tasks_search ON tasks USING GIN(to_tsvector('english', title || ' ' || COALESCE(description, '')));
```

## Business Rules

### Recurring Tasks

1. **Generation Timing**: New instances are generated at midnight UTC on the scheduled date
2. **Completion Independence**: Completing one instance does not affect other instances
3. **Edit Propagation**: Edits to recurring pattern apply to future instances only, not completed ones
4. **Deletion Behavior**: User chooses to delete all future instances or stop recurrence
5. **Month-End Handling**: Tasks scheduled for day 31 are created on the last day of months with fewer days

### Priorities

1. **Default Priority**: New tasks have no priority unless explicitly set
2. **Sort Order**: Urgent > High > Medium > Low > None
3. **Visual Indicators**: Each priority level has a distinct color (Urgent=Red, High=Orange, Medium=Yellow, Low=Blue)

### Due Dates and Reminders

1. **Default Reminder**: Tasks with due dates automatically get a reminder 1 hour before
2. **Reminder Cancellation**: Completing or deleting a task cancels all pending reminders
3. **Overdue Threshold**: Tasks are marked overdue 1 minute after their due date passes
4. **Timezone Handling**: All times stored in UTC, displayed in user's local timezone
5. **Snooze Limits**: Reminders can be snoozed up to 3 times, max 24 hours total

### Tags

1. **Tag Limit**: Maximum 10 tags per task
2. **Name Uniqueness**: Tag names must be unique per user (case-insensitive)
3. **Color Assignment**: Tags without explicit colors get auto-assigned colors from a palette
4. **Deletion Behavior**: Deleting a tag removes it from all tasks (with confirmation)
5. **Autocomplete**: Tag suggestions based on usage frequency (most used first)

### Search and Filters

1. **Search Scope**: Full-text search covers title and description fields
2. **Filter Combination**: Multiple filters use AND logic (all conditions must match)
3. **Pagination**: Results paginated at 50 tasks per page
4. **Sort Stability**: Secondary sort by creation date (newest first) when primary sort values are equal
5. **Performance**: Search queries must complete within 200ms for up to 10,000 tasks

## Assumptions

1. **User Timezone**: System assumes user's browser timezone is correct for due date display
2. **Notification Delivery**: Reminders delivered via in-app notifications (email/SMS deferred to Phase VI)
3. **Concurrent Users**: System designed for up to 1000 concurrent users per instance
4. **Task Volume**: Optimized for up to 10,000 tasks per user
5. **Tag Usage**: Average user creates 10-20 tags
6. **Recurring Patterns**: 80% of recurring tasks use daily or weekly patterns
7. **Search Frequency**: Users perform searches 5-10 times per session
8. **Priority Usage**: 60% of tasks have assigned priorities

## Non-Functional Requirements

### Performance

- Task creation/update: < 100ms response time
- Search queries: < 200ms for up to 10,000 tasks
- Filter operations: < 150ms
- Recurring task generation: < 1 minute from scheduled time
- Reminder delivery: < 30 seconds from scheduled time

### Scalability

- Support 1000+ concurrent users
- Handle 10,000+ tasks per user
- Process 100+ events per second
- Scale horizontally with additional service replicas

### Reliability

- 99.5% uptime for task operations
- Zero data loss for task operations
- Automatic retry for failed reminder deliveries
- Graceful degradation if search is slow

### Usability

- Intuitive UI for setting recurring patterns
- Clear visual indicators for priorities and due dates
- Fast autocomplete for tags (< 100ms)
- Responsive design for mobile and desktop

## References

- [Constitution v1.0.0](../../.specify/memory/constitution.md)
- [Architecture Specification](../architecture.md)
- [Event-Driven Specification](./event-driven.md)
- [API Events Specification](../api/events.md)
