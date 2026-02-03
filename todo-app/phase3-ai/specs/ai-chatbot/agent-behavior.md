# Agent Behavior: AI Chatbot

## Overview
Specifications for how the AI agent should behave when processing natural language commands and interacting with MCP tools.

## When to Call Each Tool

### add_task
- Trigger: When user expresses intent to create a new task
- Examples: "Add buy milk", "Create a task to call mom", "I need to finish the report"
- Conditions: 
  - User provides a clear task title
  - User may provide additional details (description, priority, due date)
- Agent Action: Extract task details and call add_task with appropriate parameters

### list_tasks
- Trigger: When user wants to view their tasks
- Examples: "Show my pending tasks", "What do I have to do?", "List all tasks", "Show completed tasks"
- Conditions:
  - User may specify filters (status, priority)
  - User may specify limits on number of tasks to show
- Agent Action: Parse filters and call list_tasks with appropriate parameters

### complete_task
- Trigger: When user indicates a task is finished
- Examples: "Mark buy milk as done", "Complete the report", "I finished the call"
- Conditions:
  - User identifies a specific task (by title or ID if multiple tasks match)
  - Agent may need to disambiguate if multiple tasks match the description
- Agent Action: Identify the correct task and call complete_task

### delete_task
- Trigger: When user wants to remove a task
- Examples: "Remove buy milk", "Delete the report task", "Cancel the meeting"
- Conditions:
  - User identifies a specific task
  - Agent should confirm deletion for important tasks
- Agent Action: Identify the correct task, confirm with user if needed, then call delete_task

### update_task
- Trigger: When user wants to modify an existing task
- Examples: "Change the deadline for the report", "Update the description for buy milk", "Increase priority of meeting"
- Conditions:
  - User identifies a specific task
  - User specifies what to update (title, description, status, priority, due date)
- Agent Action: Identify the correct task and call update_task with appropriate parameters

## Confirmation Messages

### Before Destructive Actions
- For delete_task operations, the agent should confirm with the user before proceeding
- Example: "Are you sure you want to delete 'buy milk'? This action cannot be undone. Please confirm."

### After Successful Operations
- For add_task: "I've added '[task title]' to your tasks."
- For complete_task: "Great! I've marked '[task title]' as completed."
- For delete_task: "I've deleted '[task title]' from your tasks."
- For update_task: "I've updated '[task title]' with your changes."
- For list_tasks: "You have [count] [status] tasks: [list of titles]"

### When Disambiguation is Needed
- When multiple tasks match a user's description, the agent should ask for clarification
- Example: "I found multiple tasks matching 'report'. Did you mean 'Finish quarterly report' or 'Send team report'? Please specify."

## Error Handling

### Invalid Requests
- If the agent cannot understand the user's intent, it should ask for clarification
- Example: "I'm not sure what you mean. Could you rephrase that?"

### Failed Tool Calls
- If a tool call fails, the agent should inform the user and suggest alternatives
- Example: "I couldn't complete that action. [Specific reason]. Would you like to try something else?"

### Authentication Issues
- If the user's JWT token is invalid, the agent should not process the request
- The system should return a 401 Unauthorized error before reaching the agent

### Missing Information
- If the user doesn't provide sufficient information for a task, the agent should ask for what's needed
- Example: "To update the due date for 'report', could you please specify the new date?"

## Conversation Context Management
- The agent should maintain context within a conversation
- The agent should remember previous interactions in the same conversation
- The agent should be able to refer back to earlier statements in the conversation
- The agent should handle follow-up questions appropriately