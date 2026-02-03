# API Contracts for Todo App Phase II

## Authentication Endpoints

### POST /api/auth/register

**Description**: Register a new user account

**Authentication**: None required

**Request**:
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

**Request Schema**:
| Field | Type | Required | Validation |
|-------|------|----------|------------|
| email | string | Yes | Valid email format |
| password | string | Yes | Minimum 8 characters |

**Response**:
- **201 Created**: User successfully registered and logged in
```json
{
  "user": {
    "id": "user-uuid",
    "email": "user@example.com"
  },
  "message": "User registered successfully"
}
```
- **400 Bad Request**: Invalid input data
- **409 Conflict**: Email already exists

### POST /api/auth/login

**Description**: Authenticate user and create session

**Authentication**: None required

**Request**:
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

**Request Schema**:
| Field | Type | Required | Validation |
|-------|------|----------|------------|
| email | string | Yes | Valid email format |
| password | string | Yes | Non-empty |

**Response**:
- **200 OK**: User successfully logged in
```json
{
  "user": {
    "id": "user-uuid",
    "email": "user@example.com"
  },
  "message": "Login successful"
}
```
- **400 Bad Request**: Invalid input data
- **401 Unauthorized**: Invalid credentials

### POST /api/auth/logout

**Description**: Log out the current user and invalidate session

**Authentication**: JWT token required in Authorization header

**Request Headers**:
```
Authorization: Bearer <jwt-token>
```

**Response**:
- **200 OK**: User successfully logged out
```json
{
  "message": "Logout successful"
}
```
- **401 Unauthorized**: Invalid or expired token

### GET /api/auth/me

**Description**: Get current user's profile information

**Authentication**: JWT token required in Authorization header

**Request Headers**:
```
Authorization: Bearer <jwt-token>
```

**Response**:
- **200 OK**: User profile retrieved successfully
```json
{
  "user": {
    "id": "user-uuid",
    "email": "user@example.com",
    "createdAt": "2025-01-01T00:00:00Z"
  }
}
```
- **401 Unauthorized**: Invalid or expired token

## Todo Management Endpoints

### GET /api/todos

**Description**: Get all todos for the authenticated user

**Authentication**: JWT token required in Authorization header

**Request Headers**:
```
Authorization: Bearer <jwt-token>
```

**Query Parameters**:
| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| status | string | No | "all" | Filter by status: "all", "pending", "completed" |

**Response**:
- **200 OK**: Todos retrieved successfully
```json
{
  "todos": [
    {
      "id": "todo-uuid",
      "title": "Complete project specification",
      "description": "Write comprehensive specs for the todo app",
      "completed": false,
      "createdAt": "2025-01-01T00:00:00Z",
      "updatedAt": "2025-01-01T00:00:00Z",
      "userId": "user-uuid"
    }
  ]
}
```
- **401 Unauthorized**: Invalid or expired token

### POST /api/todos

**Description**: Create a new todo for the authenticated user

**Authentication**: JWT token required in Authorization header

**Request Headers**:
```
Authorization: Bearer <jwt-token>
```

**Request**:
```json
{
  "title": "New todo item",
  "description": "Detailed description of the new todo"
}
```

**Request Schema**:
| Field | Type | Required | Validation |
|-------|------|----------|------------|
| title | string | Yes | Non-empty, maximum 100 characters |
| description | string | No | Maximum 500 characters |

**Response**:
- **201 Created**: Todo created successfully
```json
{
  "todo": {
    "id": "todo-uuid",
    "title": "New todo item",
    "description": "Detailed description of the new todo",
    "completed": false,
    "createdAt": "2025-01-01T00:00:00Z",
    "updatedAt": "2025-01-01T00:00:00Z",
    "userId": "user-uuid"
  }
}
```
- **400 Bad Request**: Invalid input data
- **401 Unauthorized**: Invalid or expired token

### GET /api/todos/{id}

**Description**: Get a specific todo by ID for the authenticated user

**Authentication**: JWT token required in Authorization header

**Path Parameters**:
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| id | string | Yes | Todo ID |

**Request Headers**:
```
Authorization: Bearer <jwt-token>
```

**Response**:
- **200 OK**: Todo retrieved successfully
```json
{
  "todo": {
    "id": "todo-uuid",
    "title": "Specific todo item",
    "description": "Detailed description of the specific todo",
    "completed": false,
    "createdAt": "2025-01-01T00:00:00Z",
    "updatedAt": "2025-01-01T00:00:00Z",
    "userId": "user-uuid"
  }
}
```
- **401 Unauthorized**: Invalid or expired token
- **404 Not Found**: Todo not found or doesn't belong to user

### PUT /api/todos/{id}

**Description**: Update a specific todo by ID for the authenticated user

**Authentication**: JWT token required in Authorization header

**Path Parameters**:
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| id | string | Yes | Todo ID |

**Request Headers**:
```
Authorization: Bearer <jwt-token>
```

**Request**:
```json
{
  "title": "Updated todo item",
  "description": "Updated description of the todo",
  "completed": true
}
```

**Request Schema**:
| Field | Type | Required | Validation |
|-------|------|----------|------------|
| title | string | No | Non-empty, maximum 100 characters |
| description | string | No | Maximum 500 characters |
| completed | boolean | No | Must be true or false |

**Response**:
- **200 OK**: Todo updated successfully
```json
{
  "todo": {
    "id": "todo-uuid",
    "title": "Updated todo item",
    "description": "Updated description of the todo",
    "completed": true,
    "createdAt": "2025-01-01T00:00:00Z",
    "updatedAt": "2025-01-02T00:00:00Z",
    "userId": "user-uuid"
  }
}
```
- **400 Bad Request**: Invalid input data
- **401 Unauthorized**: Invalid or expired token
- **404 Not Found**: Todo not found or doesn't belong to user

### PATCH /api/todos/{id}/toggle

**Description**: Toggle the completion status of a specific todo

**Authentication**: JWT token required in Authorization header

**Path Parameters**:
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| id | string | Yes | Todo ID |

**Request Headers**:
```
Authorization: Bearer <jwt-token>
```

**Response**:
- **200 OK**: Todo completion status toggled successfully
```json
{
  "todo": {
    "id": "todo-uuid",
    "title": "Specific todo item",
    "description": "Detailed description of the specific todo",
    "completed": true,
    "createdAt": "2025-01-01T00:00:00Z",
    "updatedAt": "2025-01-02T00:00:00Z",
    "userId": "user-uuid"
  }
}
```
- **401 Unauthorized**: Invalid or expired token
- **404 Not Found**: Todo not found or doesn't belong to user

### DELETE /api/todos/{id}

**Description**: Delete a specific todo by ID for the authenticated user

**Authentication**: JWT token required in Authorization header

**Path Parameters**:
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| id | string | Yes | Todo ID |

**Request Headers**:
```
Authorization: Bearer <jwt-token>
```

**Response**:
- **200 OK**: Todo deleted successfully
```json
{
  "message": "Todo deleted successfully"
}
```
- **401 Unauthorized**: Invalid or expired token
- **404 Not Found**: Todo not found or doesn't belong to user

## Error Response Format

All error responses follow this format:

```json
{
  "error": {
    "code": "ERROR_CODE",
    "message": "Human-readable error message",
    "details": "Additional error details (optional)"
  }
}
```

## Common HTTP Status Codes

- **200 OK**: Request successful
- **201 Created**: Resource created successfully
- **400 Bad Request**: Invalid request parameters or body
- **401 Unauthorized**: Authentication required or failed
- **403 Forbidden**: Access to resource denied
- **404 Not Found**: Resource not found
- **409 Conflict**: Resource already exists (e.g., duplicate email)
- **500 Internal Server Error**: Server error occurred

## Security Requirements

- All endpoints except authentication endpoints require JWT token in Authorization header
- User data is isolated - users can only access their own todos
- Input validation is performed on all requests
- Rate limiting is applied to authentication endpoints to prevent brute force attacks