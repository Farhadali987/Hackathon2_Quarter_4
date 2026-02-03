# Backend API Contract

## Overview
This document defines the API contract for the Todo Chatbot backend service.

## Base Path
All API endpoints are relative to: `/api`

## Endpoints

### Health Check
```
GET /health
```
**Description**: Check the health status of the backend service.

**Response**:
- Status: 200 OK
- Body: `{"status": "healthy"}`

### Get All Todos
```
GET /todos
```
**Description**: Retrieve all todos for the authenticated user.

**Response**:
- Status: 200 OK
- Body: `[{id: string, title: string, completed: boolean}]`

### Create Todo
```
POST /todos
```
**Description**: Create a new todo.

**Request Body**: `{title: string, completed: boolean}`

**Response**:
- Status: 201 Created
- Body: `{id: string, title: string, completed: boolean}`

### Update Todo
```
PUT /todos/{id}
```
**Description**: Update an existing todo.

**Path Parameter**: `id` - The ID of the todo to update

**Request Body**: `{title: string, completed: boolean}`

**Response**:
- Status: 200 OK
- Body: `{id: string, title: string, completed: boolean}`

### Delete Todo
```
DELETE /todos/{id}
```
**Description**: Delete a todo.

**Path Parameter**: `id` - The ID of the todo to delete

**Response**:
- Status: 204 No Content

### Chatbot Interaction
```
POST /chat
```
**Description**: Send a message to the chatbot and receive a response.

**Request Body**: `{message: string}`

**Response**:
- Status: 200 OK
- Body: `{response: string}`