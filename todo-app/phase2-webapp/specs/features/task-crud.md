# Task Management Features: CRUD Operations

## User Stories

### Create Task
**As a** registered user  
**I want** to create new tasks  
**So that** I can keep track of things I need to do  

**Acceptance Criteria:**
- User can navigate to the task creation form
- User can enter task title, description, and priority
- User can assign tags and due date to the task
- System validates required fields before submission
- System creates the task and associates it with the logged-in user
- Created task appears in the user's task list immediately
- User receives confirmation of successful creation

### Read Tasks
**As a** registered user  
**I want** to view my tasks  
**So that** I can see what I need to do  

**Acceptance Criteria:**
- User can view all their tasks on the dashboard
- Tasks display relevant information (title, description, status, due date)
- System only shows tasks belonging to the logged-in user
- User can filter tasks by status (active, completed)
- User can sort tasks by due date, priority, or creation date
- Pagination is implemented for large task lists

### Update Task
**As a** registered user  
**I want** to edit my existing tasks  
**So that** I can keep the information accurate and up-to-date  

**Acceptance Criteria:**
- User can click on a task to edit its details
- User can modify task title, description, priority, tags, and due date
- System validates changes before saving
- Updated task reflects changes immediately in the list
- User receives confirmation of successful update
- System prevents unauthorized users from editing others' tasks

### Delete Task
**As a** registered user  
**I want** to remove tasks I no longer need  
**So that** I can keep my task list clean and organized  

**Acceptance Criteria:**
- User can select a task for deletion
- System shows confirmation dialog before deletion
- User confirms deletion to proceed
- System removes the task from the database
- Deleted task disappears from the user's task list
- System prevents unauthorized users from deleting others' tasks

### Toggle Task Complete
**As a** registered user  
**I want** to mark tasks as complete/incomplete  
**So that** I can track my progress  

**Acceptance Criteria:**
- User can toggle the completion status of a task
- Visual indication changes when task status is toggled
- System updates the task status in the database
- Change reflects immediately in the task list
- System prevents unauthorized users from modifying others' tasks

## Examples

### Example 1: Creating a Task
1. User clicks "New Task" button
2. User fills in title "Buy groceries", description "Milk, eggs, bread", sets priority to "Medium"
3. User adds tags "shopping" and sets due date to tomorrow
4. User clicks "Save Task"
5. System validates input and creates the task
6. New task appears in the task list with status "Active"

### Example 2: Updating a Task
1. User finds task "Prepare presentation" in their list
2. User clicks edit icon
3. User updates description and changes due date
4. User clicks "Save Changes"
5. System validates and updates the task
6. Updated task reflects changes in the list

### Example 3: Deleting a Task
1. User selects task "Old appointment" for deletion
2. Confirmation dialog appears: "Are you sure you want to delete this task?"
3. User clicks "Yes, Delete"
4. System removes the task from database
5. Task disappears from the user's list

### Example 4: Toggling Task Status
1. User sees task "Send report" with status "Active"
2. User clicks the checkbox next to the task
3. Task status changes to "Completed"
4. Visual appearance changes to indicate completion
5. System updates the task status in the database

### Example 5: Viewing Tasks
1. User logs in and navigates to dashboard
2. User sees their list of tasks
3. Tasks are sorted by due date (nearest first)
4. User can filter to see only active or completed tasks
5. User can sort by priority or creation date