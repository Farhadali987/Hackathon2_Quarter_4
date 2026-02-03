# UI Components Specification: Key Components

## Overview

The UI is built with reusable components that follow consistent design patterns and functionality. These components are designed to be modular, accessible, and maintainable.

## Key Components

### TaskForm Component
- **Purpose**: Allows users to create or edit tasks
- **Props**:
  - `initialData` (optional): Pre-fill form with existing task data
  - `onSubmit`: Callback function when form is submitted
  - `onCancel`: Callback function when form is cancelled
- **Features**:
  - Title input field (required)
  - Description textarea
  - Priority selection (low, medium, high)
  - Tags input with autocomplete
  - Due date picker
  - Form validation
  - Error messaging
  - Submit and cancel buttons
- **Styling**:
  - Responsive layout
  - Consistent spacing and typography
  - Focus states for accessibility
  - Loading states during submission
- **Accessibility**:
  - Proper labels for all form fields
  - Error messages associated with inputs
  - Keyboard navigation support

### TaskList Component
- **Purpose**: Displays a list of tasks with filtering and sorting capabilities
- **Props**:
  - `tasks`: Array of task objects to display
  - `onToggleComplete`: Callback when task completion status changes
  - `onEdit`: Callback when task edit is initiated
  - `onDelete`: Callback when task deletion is initiated
- **Features**:
  - Displays task title, description, priority, due date, and status
  - Visual indicators for task status (completed/incomplete)
  - Filtering controls (active, completed, all)
  - Sorting options (due date, priority, creation date)
  - Empty state when no tasks exist
  - Loading state during data fetch
  - Pagination controls for large lists
- **Styling**:
  - Card-based layout for individual tasks
  - Color coding by priority
  - Hover effects for interactivity
  - Responsive grid/list layout
- **Accessibility**:
  - Proper heading hierarchy
  - Keyboard navigable controls
  - Screen reader announcements for status changes

### Navbar Component
- **Purpose**: Provides consistent navigation across the application
- **Props**:
  - `user`: User object containing display information
  - `currentPage`: Identifier for current page to highlight active link
- **Features**:
  - Logo/branding element
  - Navigation links (Dashboard, Profile, etc.)
  - Active page highlighting
  - User profile dropdown with:
    - User name/email
    - Profile link
    - Logout option
  - Mobile hamburger menu
- **Styling**:
  - Fixed positioning at top of page
  - Consistent height and padding
  - Brand colors and typography
  - Responsive behavior for mobile
- **Accessibility**:
  - Semantic navigation landmark
  - Keyboard accessible dropdown
  - Proper focus management

### LoginForm Component
- **Purpose**: Handles user authentication
- **Props**:
  - `onLogin`: Callback function when login is successful
- **Features**:
  - Email input field
  - Password input field
  - Remember me checkbox
  - Forgot password link
  - Form validation
  - Error messaging
  - Loading state during submission
- **Styling**:
  - Clean, minimal design
  - Consistent input styling
  - Proper spacing between elements
  - Focus states for accessibility
- **Accessibility**:
  - Proper labels for all inputs
  - Error messages associated with inputs
  - Password visibility toggle
  - Keyboard navigation support

### RegisterForm Component
- **Purpose**: Handles new user registration
- **Props**:
  - `onRegister`: Callback function when registration is successful
- **Features**:
  - Name input field
  - Email input field
  - Password input field with strength indicator
  - Confirm password field
  - Terms and conditions agreement
  - Form validation
  - Error messaging
  - Loading state during submission
- **Styling**:
  - Clean, minimal design
  - Consistent input styling
  - Password strength visualization
  - Proper spacing between elements
  - Focus states for accessibility
- **Accessibility**:
  - Proper labels for all inputs
  - Error messages associated with inputs
  - Password visibility toggle
  - Keyboard navigation support

### TaskItem Component
- **Purpose**: Displays a single task with interactive elements
- **Props**:
  - `task`: Task object to display
  - `onToggleComplete`: Callback when completion status changes
  - `onEdit`: Callback when edit is initiated
  - `onDelete`: Callback when deletion is initiated
- **Features**:
  - Title display with strikethrough when completed
  - Description preview
  - Priority indicator
  - Due date display with overdue warning
  - Completion checkbox
  - Edit and delete buttons
  - Tag display
- **Styling**:
  - Card-based layout
  - Color coding by priority
  - Visual feedback for completed tasks
  - Hover effects for interactive elements
- **Accessibility**:
  - Proper semantic markup
  - Keyboard accessible controls
  - Screen reader announcements for status changes

### Alert/Notification Component
- **Purpose**: Displays system messages and notifications
- **Props**:
  - `type`: Type of alert (info, success, warning, error)
  - `message`: Message to display
  - `onDismiss`: Callback when alert is dismissed (optional)
- **Features**:
  - Different styling based on alert type
  - Auto-dismiss after timeout (configurable)
  - Dismiss button
  - Close animation
- **Styling**:
  - Consistent styling for different types
  - Appropriate icons for each type
  - Smooth animations
  - Proper z-index for overlay
- **Accessibility**:
  - Screen reader announcements
  - Keyboard accessible dismissal
  - Proper ARIA roles

### LoadingSpinner Component
- **Purpose**: Indicates loading state during data fetching or processing
- **Props**:
  - `size`: Size of spinner (small, medium, large)
  - `message`: Optional message to display with spinner
- **Features**:
  - Animated spinner
  - Optional text message
  - Accessible to screen readers
- **Styling**:
  - Consistent animation
  - Appropriate sizing options
  - Centered positioning when needed
- **Accessibility**:
  - ARIA live region for screen readers
  - Proper role designation

## Component Composition

### Dashboard Page Composition
```
ProtectedLayout
  └── Navbar
  └── TaskForm (for creating new tasks)
  └── Filter/Sort Controls
  └── TaskList
      └── TaskItem (for each task)
  └── Pagination
```

### Task Detail Page Composition
```
ProtectedLayout
  └── Navbar
  └── TaskDetail
      └── TaskForm (in edit mode)
```

### Authentication Pages Composition
```
PublicLayout
  └── LoginForm/RegisterForm
  └── Navigation Links
```

## Styling Guidelines

### Consistency
- Use consistent spacing (theme-defined units)
- Maintain consistent typography scale
- Apply consistent color palette
- Use consistent border-radius values
- Maintain consistent shadow depths

### Responsiveness
- Mobile-first approach
- Breakpoints defined in theme
- Flexible layouts using CSS Grid/Flexbox
- Appropriate touch target sizes

### Theming
- Centralized theme definition
- Support for light/dark modes
- CSS custom properties for easy customization
- Consistent component variants