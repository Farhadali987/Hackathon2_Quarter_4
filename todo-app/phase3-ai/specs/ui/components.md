# UI Components Specification

## Overview

This specification defines the reusable UI components for the chatbot interface, including chat bubbles, input forms, and loading states.

## Component: Chat Bubble

### Description
Displays individual messages in the conversation, with different styling for user and bot messages.

### Props Interface
```typescript
interface ChatBubbleProps {
  message: string;
  sender: 'user' | 'bot';
  timestamp?: string;
  actionPerformed?: string;
  taskDetails?: TaskDetails;
  status?: 'sent' | 'delivered' | 'error';
}
```

### Visual Design
- **User Messages**: Positioned on the right, with blue background and white text
- **Bot Messages**: Positioned on the left, with gray background and dark text
- **Timestamp**: Displayed below the message in small, muted text
- **Task Details**: If present, displayed in a structured format below the message
- **Status Indicator**: Small icon showing message status (for user messages)

### Behavior
- Messages are automatically scrolled into view when added
- Long messages are wrapped appropriately
- Timestamps are formatted consistently (e.g., "10:00 AM" or "2 minutes ago")

### Example Usage
```jsx
<ChatBubble 
  message="I've added 'buy groceries' to your tasks."
  sender="bot"
  timestamp="10:00 AM"
  actionPerformed="add_task"
  taskDetails={{
    taskId: "task_67890",
    title: "buy groceries",
    status: "pending"
  }}
/>
```

## Component: Input Form

### Description
Provides the interface for users to enter and send messages to the chatbot.

### Props Interface
```typescript
interface InputFormProps {
  onSend: (message: string) => void;
  placeholder?: string;
  disabled?: boolean;
  autoFocus?: boolean;
}
```

### Visual Design
- Text input field with rounded corners
- Send button with icon (e.g., paper plane)
- Auto-resizing text area that expands with content
- Clear visual distinction when disabled

### Behavior
- Submit on Enter key (with Shift+Enter for new line)
- Submit button is disabled when input is empty
- Input field automatically focuses on page load
- Visual feedback during message submission

### Example Usage
```jsx
<InputForm 
  onSend={handleSendMessage}
  placeholder="Type a message..."
  disabled={isProcessing}
/>
```

## Component: Loading States

### Description
Provides visual feedback during different loading states in the chat interface.

### Types of Loading States

#### 1. Message Sending
- Visual indicator in the input area while message is being sent
- Message bubble shows "sending" status until confirmed

#### 2. Bot Processing
- Special bot message bubble with animated loading indicator
- Appears immediately after user sends a message
- Disappears when bot response is received

#### 3. Initial Load
- Full screen loading indicator when loading conversation history
- Appears briefly during page load

### Props Interface
```typescript
interface LoadingSpinnerProps {
  type: 'message' | 'bot-response' | 'page';
  message?: string;
}
```

### Visual Design
- **Message Sending**: Small spinner next to the message bubble
- **Bot Processing**: Animated bubble with three dots pulsing
- **Page Loading**: Full-screen spinner with app logo

### Example Usage
```jsx
// Message sending indicator
<LoadingSpinner type="message" />

// Bot processing indicator
<LoadingSpinner type="bot-response" message="Thinking..." />

// Page loading indicator
<LoadingSpinner type="page" />
```

## Component: Task Preview

### Description
Displays task information in a structured format within chat bubbles when tasks are created, updated, or referenced.

### Props Interface
```typescript
interface TaskPreviewProps {
  task: TaskDetails;
  compact?: boolean;
}
```

### Visual Design
- Card-like appearance with subtle border
- Color-coded status indicator (green for completed, blue for pending)
- Clear display of task title and due date
- Compact mode for inline previews

### Example Usage
```jsx
<TaskPreview 
  task={{
    taskId: "task_67890",
    title: "buy groceries",
    status: "pending",
    dueDate: "2026-01-05T18:00:00Z"
  }}
  compact={false}
/>
```

## Component: Conversation Header

### Description
Displays information about the current conversation at the top of the chat interface.

### Props Interface
```typescript
interface ConversationHeaderProps {
  title: string;
  participant: string;
  status?: 'online' | 'offline' | 'away';
}
```

### Visual Design
- Clean header with conversation title
- Participant status indicator
- Consistent styling with the app's header

### Example Usage
```jsx
<ConversationHeader 
  title="Task Management"
  participant="Todo Assistant"
  status="online"
/>
```

## Styling Guidelines

### Color Palette
- **User Message Background**: #3B82F6 (blue-500)
- **Bot Message Background**: #E5E7EB (gray-200)
- **User Text**: #FFFFFF (white)
- **Bot Text**: #1F2937 (gray-800)
- **Timestamp Text**: #9CA3AF (gray-400)
- **Status Icons**: #10B981 (green-500) for success, #EF4444 (red-500) for errors

### Typography
- **Message Text**: 14px, regular weight
- **Task Titles**: 14px, medium weight
- **Timestamps**: 12px, regular weight, italic
- **Headers**: 16px, semibold weight

### Spacing
- **Message Padding**: 12px 16px
- **Message Margin**: 8px 0
- **Bubble Border Radius**: 18px
- **Input Area Height**: 60px minimum