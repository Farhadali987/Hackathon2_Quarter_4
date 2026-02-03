# Natural Language Chatbot Features

## Natural Language Behaviors

The AI chatbot will understand and respond to various natural language commands for todo management:

- Adding tasks: "Add buy milk", "Create a task to call mom", "I need to finish the report"
- Listing tasks: "Show my pending tasks", "What do I have to do?", "List all tasks"
- Completing tasks: "Mark buy milk as done", "Complete the report", "I finished the call"
- Deleting tasks: "Remove buy milk", "Delete the report task", "Cancel the meeting"
- Updating tasks: "Change the deadline for the report", "Update the description for buy milk"

## Acceptance Criteria

### Adding Tasks
- **AC-001**: When user says "Add buy milk", the system creates a new task with title "buy milk"
- **AC-002**: When user provides additional details, the system captures them as task description
- **AC-003**: The system confirms task creation with a natural language response

### Listing Tasks
- **AC-004**: When user requests to see tasks, the system lists all tasks in natural language
- **AC-005**: The system can filter tasks by status (pending, completed) based on user request
- **AC-006**: The system provides a summary count of tasks when requested

### Completing Tasks
- **AC-007**: When user indicates a task is complete, the system updates the task status
- **AC-008**: The system confirms completion with a natural language response
- **AC-009**: The system can handle ambiguous task references by asking for clarification

### Deleting Tasks
- **AC-010**: When user requests to delete a task, the system confirms before deletion
- **AC-011**: The system provides feedback after successful deletion
- **AC-012**: The system handles requests to delete non-existent tasks gracefully

### Updating Tasks
- **AC-013**: When user requests to update a task, the system modifies the appropriate field
- **AC-014**: The system confirms updates with a natural language response
- **AC-015**: The system handles ambiguous update requests by asking for clarification

## Example Commands

| User Command | System Response |
|--------------|-----------------|
| "Add buy milk" | "I've added 'buy milk' to your tasks." |
| "Show pending tasks" | "You have 3 pending tasks: buy milk, call mom, finish report." |
| "Mark buy milk as done" | "Great! I've marked 'buy milk' as completed." |
| "Remove call mom" | "Are you sure you want to delete 'call mom'? Please confirm." |
| "Change the deadline for the report" | "I can help with that. What would you like the new deadline to be?" |