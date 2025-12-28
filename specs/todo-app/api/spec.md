# Todo Application API Specification

## Overview

This document specifies the REST API for the Todo Application. The API follows RESTful principles with JSON request/response bodies and standard HTTP status codes.

## Base URL

All API endpoints are relative to:
- Development: `http://localhost:8000/api/v1`
- Production: `https://api.todoapp.com/v1`

## Authentication

All endpoints except authentication endpoints require a valid JWT token in the Authorization header:
```
Authorization: Bearer <jwt_token>
```

## Common Headers

All requests should include:
- `Content-Type: application/json` for requests with body
- `Accept: application/json` for responses

## Common Response Format

Successful responses typically return the requested resource or operation result:
```json
{
  "data": { /* resource data */ },
  "message": "Operation successful"
}
```

Error responses follow this format:
```json
{
  "error": {
    "code": "ERROR_CODE",
    "message": "Human-readable error message",
    "details": { /* optional error details */ }
  }
}
```

## HTTP Status Codes

- `200` - OK: Request successful
- `201` - Created: Resource successfully created
- `204` - No Content: Request successful, no content to return
- `400` - Bad Request: Invalid request format or parameters
- `401` - Unauthorized: Authentication required or invalid
- `403` - Forbidden: Insufficient permissions
- `404` - Not Found: Resource does not exist
- `409` - Conflict: Resource already exists or conflict
- `422` - Unprocessable Entity: Validation error
- `500` - Internal Server Error: Server error

---

## Authentication Endpoints

### POST /auth/register
Register a new user account.

#### Request Body
```json
{
  "email": "user@example.com",
  "name": "John Doe",
  "password": "securePassword123"
}
```

#### Validations
- `email`: Required, valid email format, unique
- `name`: Required, 2-50 characters
- `password`: Required, minimum 8 characters with complexity

#### Responses
- `201`: User successfully registered, returns user object
- `400`: Invalid request format
- `409`: User with email already exists

### POST /auth/login
Authenticate a user and return JWT tokens.

#### Request Body
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

#### Responses
- `200`: Authentication successful, returns tokens and user info
  ```json
  {
    "data": {
      "access_token": "jwt_access_token",
      "refresh_token": "jwt_refresh_token",
      "user": { /* user object */ }
    }
  }
  ```
- `400`: Invalid request format
- `401`: Invalid credentials

### POST /auth/logout
Invalidate the current session.

#### Request Headers
- `Authorization: Bearer <access_token>`

#### Responses
- `204`: Successfully logged out
- `401`: Invalid or expired token

### GET /auth/profile
Get current user profile information.

#### Request Headers
- `Authorization: Bearer <access_token>`

#### Responses
- `200`: Successfully retrieved user profile
  ```json
  {
    "data": { /* user object */ }
  }
  ```
- `401`: Invalid or expired token

### PUT /auth/profile
Update current user profile information.

#### Request Headers
- `Authorization: Bearer <access_token>`

#### Request Body
```json
{
  "name": "Updated Name",
  "email": "updated@example.com"
}
```

#### Responses
- `200`: Successfully updated user profile
- `400`: Invalid request format
- `401`: Invalid or expired token
- `409`: Email already in use by another user

---

## Todo Endpoints

### GET /todos
List todos for the authenticated user with optional filters.

#### Request Headers
- `Authorization: Bearer <access_token>`

#### Query Parameters
- `status`: Filter by status (pending, in-progress, completed)
- `priority`: Filter by priority (low, medium, high, urgent)
- `due_date_from`: Filter todos with due date after this date
- `due_date_to`: Filter todos with due date before this date
- `search`: Search in title and description
- `sort`: Sort by field (created_at, updated_at, due_date, priority) with optional direction (e.g., "created_at:desc")
- `page`: Page number (default: 1)
- `limit`: Items per page (default: 10, max: 100)

#### Responses
- `200`: Successfully retrieved todos list
  ```json
  {
    "data": {
      "items": [ /* array of todo objects */ ],
      "pagination": {
        "page": 1,
        "limit": 10,
        "total": 100,
        "total_pages": 10
      }
    }
  }
  ```
- `400`: Invalid query parameters
- `401`: Invalid or expired token

### POST /todos
Create a new todo for the authenticated user.

#### Request Headers
- `Authorization: Bearer <access_token>`

#### Request Body
```json
{
  "title": "New Todo Title",
  "description": "Optional description of the todo",
  "priority": "medium",
  "due_date": "2023-12-31T10:00:00Z",
  "tags": ["work", "important"]
}
```

#### Validations
- `title`: Required, 1-255 characters
- `description`: Optional, 0-1000 characters
- `priority`: Required, one of ["low", "medium", "high", "urgent"]
- `due_date`: Optional, valid ISO 8601 datetime
- `tags`: Optional, array of strings (max 10 tags, 20 chars each)

#### Responses
- `201`: Todo successfully created
  ```json
  {
    "data": { /* created todo object */ }
  }
  ```
- `400`: Invalid request format or validation error
- `401`: Invalid or expired token

### GET /todos/{id}
Get a specific todo by ID.

#### Path Parameters
- `id`: UUID of the todo

#### Request Headers
- `Authorization: Bearer <access_token>`

#### Responses
- `200`: Successfully retrieved todo
  ```json
  {
    "data": { /* todo object */ }
  }
  ```
- `401`: Invalid or expired token
- `403`: Todo does not belong to the user
- `404`: Todo not found

### PUT /todos/{id}
Update an existing todo.

#### Path Parameters
- `id`: UUID of the todo

#### Request Headers
- `Authorization: Bearer <access_token>`

#### Request Body
```json
{
  "title": "Updated Todo Title",
  "description": "Updated description of the todo",
  "priority": "high",
  "due_date": "2023-12-31T10:00:00Z",
  "status": "in-progress",
  "tags": ["work", "urgent"]
}
```

#### Validations
- Same as POST /todos, all fields are optional but validated if provided

#### Responses
- `200`: Todo successfully updated
  ```json
  {
    "data": { /* updated todo object */ }
  }
  ```
- `400`: Invalid request format or validation error
- `401`: Invalid or expired token
- `403`: Todo does not belong to the user
- `404`: Todo not found

### PATCH /todos/{id}/complete
Mark a todo as completed or incomplete.

#### Path Parameters
- `id`: UUID of the todo

#### Request Headers
- `Authorization: Bearer <access_token>`

#### Request Body
```json
{
  "completed": true
}
```

#### Responses
- `200`: Todo status successfully updated
  ```json
  {
    "data": { /* updated todo object */ }
  }
  ```
- `400`: Invalid request format
- `401`: Invalid or expired token
- `403`: Todo does not belong to the user
- `404`: Todo not found

### DELETE /todos/{id}
Delete a specific todo.

#### Path Parameters
- `id`: UUID of the todo

#### Request Headers
- `Authorization: Bearer <access_token>`

#### Responses
- `204`: Todo successfully deleted
- `401`: Invalid or expired token
- `403`: Todo does not belong to the user
- `404`: Todo not found

### GET /todos/search
Search todos with keyword matching.

#### Request Headers
- `Authorization: Bearer <access_token>`

#### Query Parameters
- `q`: Search query string (required)
- `limit`: Maximum results to return (default: 20, max: 100)

#### Responses
- `200`: Successfully searched todos
  ```json
  {
    "data": [ /* array of matching todo objects */ ]
  }
  ```
- `400`: Missing or invalid search query
- `401`: Invalid or expired token

---

## AI Endpoints

### POST /ai/todos
Process natural language input to create or modify todos.

#### Request Headers
- `Authorization: Bearer <access_token>`

#### Request Body
```json
{
  "command": "Add a todo to buy groceries tomorrow",
  "language": "en"  // "en" for English, "ur" for Urdu
}
```

#### Validations
- `command`: Required, 1-500 characters
- `language`: Optional, default "en", one of ["en", "ur"]

#### Responses
- `200`: Successfully processed command
  ```json
  {
    "data": {
      "action": "create",  // "create", "update", "complete", "delete", etc.
      "todo": { /* todo object if applicable */ },
      "message": "Human-readable result message"
    }
  }
  ```
- `400`: Invalid request format
- `401`: Invalid or expired token
- `422`: Unable to understand the command

### GET /ai/suggestions
Get AI-powered suggestions for the user.

#### Request Headers
- `Authorization: Bearer <access_token>`

#### Query Parameters
- `type`: Type of suggestion (priority, category, time, all)

#### Responses
- `200`: Successfully retrieved suggestions
  ```json
  {
    "data": {
      "suggestions": [
        {
          "type": "priority",
          "value": "high",
          "confidence": 0.85,
          "rationale": "Based on due date and keywords"
        }
      ]
    }
  }
  ```
- `400`: Invalid query parameters
- `401`: Invalid or expired token

### POST /ai/voice
Process voice command input.

#### Request Headers
- `Authorization: Bearer <access_token>`

#### Request Body
```json
{
  "audio_data": "base64_encoded_audio",
  "language": "en"  // "en" for English, "ur" for Urdu
}
```

#### Responses
- `200`: Successfully processed voice command
  ```json
  {
    "data": {
      "transcript": "The transcribed text",
      "action": "create",  // "create", "update", "complete", "delete", etc.
      "todo": { /* todo object if applicable */ },
      "message": "Human-readable result message"
    }
  }
  ```
- `400`: Invalid request format
- `401`: Invalid or expired token
- `422`: Unable to understand the voice command

---

## Error Codes

### Authentication Errors
- `AUTH_001`: Invalid credentials
- `AUTH_002`: Token expired
- `AUTH_003`: Token invalid
- `AUTH_004`: Insufficient permissions

### Todo Errors
- `TODO_001`: Todo not found
- `TODO_002`: Todo already completed
- `TODO_003`: Invalid todo status
- `TODO_004`: Invalid todo priority
- `TODO_005`: Todo belongs to another user

### Validation Errors
- `VAL_001`: Required field missing
- `VAL_002`: Invalid field format
- `VAL_003`: Field length exceeded
- `VAL_004`: Invalid enum value
- `VAL_005`: Invalid date format

### System Errors
- `SYS_001`: Internal server error
- `SYS_002`: Database connection error
- `SYS_003`: Service unavailable
- `SYS_004`: Rate limit exceeded