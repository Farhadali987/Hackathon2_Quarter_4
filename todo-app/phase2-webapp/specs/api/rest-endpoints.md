# REST API Endpoints Specification

## Authentication Endpoints

### Register User
- **Endpoint**: `POST /api/auth/register`
- **Authentication**: Public
- **Description**: Creates a new user account
- **Request Headers**:
  - `Content-Type: application/json`

#### Request Schema
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| email | string | Yes | User's email address |
| password | string | Yes | User's password (min 8 characters) |
| name | string | No | User's display name |

#### Response Schema
| Field | Type | Description |
|-------|------|-------------|
| success | boolean | Indicates if registration was successful |
| message | string | Response message |
| user | object | User object (excluding sensitive data) |

#### Example Request
```json
{
  "email": "user@example.com",
  "password": "securePassword123",
  "name": "John Doe"
}
```

#### Example Response (Success)
```json
{
  "success": true,
  "message": "Registration successful",
  "user": {
    "id": "uuid-string",
    "email": "user@example.com",
    "name": "John Doe"
  }
}
```

### Login User
- **Endpoint**: `POST /api/auth/login`
- **Authentication**: Public
- **Description**: Authenticates user and returns JWT
- **Request Headers**:
  - `Content-Type: application/json`

#### Request Schema
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| email | string | Yes | User's email address |
| password | string | Yes | User's password |

#### Response Schema
| Field | Type | Description |
|-------|------|-------------|
| success | boolean | Indicates if login was successful |
| message | string | Response message |
| token | string | JWT token for authentication |
| user | object | User object (excluding sensitive data) |

#### Example Request
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

#### Example Response (Success)
```json
{
  "success": true,
  "message": "Login successful",
  "token": "jwt-token-string",
  "user": {
    "id": "uuid-string",
    "email": "user@example.com",
    "name": "John Doe"
  }
}
```

### Logout User
- **Endpoint**: `POST /api/auth/logout`
- **Authentication**: Required (JWT in header)
- **Description**: Logs out the current user
- **Request Headers**:
  - `Authorization: Bearer <jwt_token>`

#### Response Schema
| Field | Type | Description |
|-------|------|-------------|
| success | boolean | Indicates if logout was successful |
| message | string | Response message |

#### Example Response
```json
{
  "success": true,
  "message": "Logout successful"
}
```

### Get Current User
- **Endpoint**: `GET /api/auth/me`
- **Authentication**: Required (JWT in header)
- **Description**: Retrieves information about the currently authenticated user
- **Request Headers**:
  - `Authorization: Bearer <jwt_token>`

#### Response Schema
| Field | Type | Description |
|-------|------|-------------|
| user | object | User object (excluding sensitive data) |

#### Example Response (Success)
```json
{
  "user": {
    "id": "uuid-string",
    "email": "user@example.com",
    "name": "John Doe",
    "createdAt": "2023-01-01T00:00:00.000Z"
  }
}
```

## Task Management Endpoints

### Get All Tasks
- **Endpoint**: `GET /api/tasks`
- **Authentication**: Required (JWT in header)
- **Description**: Retrieves all tasks for the authenticated user
- **Request Headers**:
  - `Authorization: Bearer <jwt_token>`

#### Query Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| status | string | No | Filter by task status ('active', 'completed') |
| sortBy | string | No | Sort by field ('dueDate', 'priority', 'createdAt') |
| sortOrder | string | No | Sort order ('asc', 'desc') |
| page | number | No | Page number for pagination |
| limit | number | No | Number of tasks per page |

#### Response Schema
| Field | Type | Description |
|-------|------|-------------|
| tasks | array | Array of task objects |
| totalCount | number | Total number of tasks matching the query |
| currentPage | number | Current page number |
| totalPages | number | Total number of pages |

#### Example Response
```json
{
  "tasks": [
    {
      "id": "uuid-string",
      "title": "Complete project proposal",
      "description": "Finish the proposal document for client review",
      "completed": false,
      "priority": "high",
      "tags": ["work", "important"],
      "dueDate": "2023-12-31T23:59:59.000Z",
      "userId": "user-uuid-string",
      "createdAt": "2023-01-01T00:00:00.000Z",
      "updatedAt": "2023-01-01T00:00:00.000Z"
    }
  ],
  "totalCount": 1,
  "currentPage": 1,
  "totalPages": 1
}
```

### Create Task
- **Endpoint**: `POST /api/tasks`
- **Authentication**: Required (JWT in header)
- **Description**: Creates a new task for the authenticated user
- **Request Headers**:
  - `Authorization: Bearer <jwt_token>`
  - `Content-Type: application/json`

#### Request Schema
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| title | string | Yes | Task title (max 255 characters) |
| description | string | No | Task description |
| priority | string | No | Task priority ('low', 'medium', 'high') - defaults to 'medium' |
| tags | array | No | Array of tag strings |
| dueDate | string | No | Due date in ISO format |

#### Response Schema
| Field | Type | Description |
|-------|------|-------------|
| task | object | Created task object |

#### Example Request
```json
{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread, fruits",
  "priority": "medium",
  "tags": ["shopping", "personal"],
  "dueDate": "2023-12-31T23:59:59.000Z"
}
```

#### Example Response
```json
{
  "task": {
    "id": "uuid-string",
    "title": "Buy groceries",
    "description": "Milk, eggs, bread, fruits",
    "completed": false,
    "priority": "medium",
    "tags": ["shopping", "personal"],
    "dueDate": "2023-12-31T23:59:59.000Z",
    "userId": "user-uuid-string",
    "createdAt": "2023-01-01T00:00:00.000Z",
    "updatedAt": "2023-01-01T00:00:00.000Z"
  }
}
```

### Get Task by ID
- **Endpoint**: `GET /api/tasks/{id}`
- **Authentication**: Required (JWT in header)
- **Description**: Retrieves a specific task by ID
- **Request Headers**:
  - `Authorization: Bearer <jwt_token>`

#### Path Parameters
| Parameter | Type | Description |
|-----------|------|-------------|
| id | string | Task ID |

#### Response Schema
| Field | Type | Description |
|-------|------|-------------|
| task | object | Task object |

#### Example Response
```json
{
  "task": {
    "id": "uuid-string",
    "title": "Complete project proposal",
    "description": "Finish the proposal document for client review",
    "completed": false,
    "priority": "high",
    "tags": ["work", "important"],
    "dueDate": "2023-12-31T23:59:59.000Z",
    "userId": "user-uuid-string",
    "createdAt": "2023-01-01T00:00:00.000Z",
    "updatedAt": "2023-01-01T00:00:00.000Z"
  }
}
```

### Update Task
- **Endpoint**: `PUT /api/tasks/{id}`
- **Authentication**: Required (JWT in header)
- **Description**: Updates an existing task
- **Request Headers**:
  - `Authorization: Bearer <jwt_token>`
  - `Content-Type: application/json`

#### Path Parameters
| Parameter | Type | Description |
|-----------|------|-------------|
| id | string | Task ID |

#### Request Schema
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| title | string | No | Task title (max 255 characters) |
| description | string | No | Task description |
| completed | boolean | No | Task completion status |
| priority | string | No | Task priority ('low', 'medium', 'high') |
| tags | array | No | Array of tag strings |
| dueDate | string | No | Due date in ISO format |

#### Response Schema
| Field | Type | Description |
|-------|------|-------------|
| task | object | Updated task object |

#### Example Request
```json
{
  "title": "Updated task title",
  "completed": true,
  "priority": "low"
}
```

#### Example Response
```json
{
  "task": {
    "id": "uuid-string",
    "title": "Updated task title",
    "description": "Original description",
    "completed": true,
    "priority": "low",
    "tags": ["work"],
    "dueDate": "2023-12-31T23:59:59.000Z",
    "userId": "user-uuid-string",
    "createdAt": "2023-01-01T00:00:00.000Z",
    "updatedAt": "2023-01-02T00:00:00.000Z"
  }
}
```

### Delete Task
- **Endpoint**: `DELETE /api/tasks/{id}`
- **Authentication**: Required (JWT in header)
- **Description**: Deletes a specific task
- **Request Headers**:
  - `Authorization: Bearer <jwt_token>`

#### Path Parameters
| Parameter | Type | Description |
|-----------|------|-------------|
| id | string | Task ID |

#### Response Schema
| Field | Type | Description |
|-------|------|-------------|
| success | boolean | Indicates if deletion was successful |
| message | string | Response message |

#### Example Response
```json
{
  "success": true,
  "message": "Task deleted successfully"
}
```

### Toggle Task Complete
- **Endpoint**: `PATCH /api/tasks/{id}/toggle`
- **Authentication**: Required (JWT in header)
- **Description**: Toggles the completion status of a task
- **Request Headers**:
  - `Authorization: Bearer <jwt_token>`

#### Path Parameters
| Parameter | Type | Description |
|-----------|------|-------------|
| id | string | Task ID |

#### Response Schema
| Field | Type | Description |
|-------|------|-------------|
| task | object | Updated task object with toggled completion status |

#### Example Response
```json
{
  "task": {
    "id": "uuid-string",
    "title": "Complete project proposal",
    "description": "Finish the proposal document for client review",
    "completed": true,  // Status has been toggled
    "priority": "high",
    "tags": ["work", "important"],
    "dueDate": "2023-12-31T23:59:59.000Z",
    "userId": "user-uuid-string",
    "createdAt": "2023-01-01T00:00:00.000Z",
    "updatedAt": "2023-01-02T00:00:00.000Z"
  }
}
```