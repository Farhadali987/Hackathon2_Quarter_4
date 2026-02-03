# Phase II Web Application Specification

## Overview

The primary objective of Phase II is to transform the existing console-based todo application into a full-featured, multi-user web application. This phase will establish the foundation for a scalable, authenticated web platform that allows multiple users to securely manage their personal tasks.

## Features

### Authentication
- User registration and login with Better Auth
- JWT-based session management
- User data isolation

### Task Management
- Create, Read, Update, Delete operations for tasks
- Toggle task completion status
- Task filtering and sorting

## Technical Requirements

### Frontend
- Next.js 14+ with App Router
- React 18+
- TypeScript
- Tailwind CSS
- Better Auth integration

### Backend
- Next.js API Routes
- Better Auth for authentication
- Prisma ORM
- Neon Postgres Database

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Authenticate user
- `POST /api/auth/logout` - Logout user
- `GET /api/auth/me` - Get current user

### Task Management
- `GET /api/tasks` - Get all user tasks
- `POST /api/tasks` - Create new task
- `GET /api/tasks/:id` - Get specific task
- `PUT /api/tasks/:id` - Update task
- `DELETE /api/tasks/:id` - Delete task
- `PATCH /api/tasks/:id/toggle` - Toggle task completion

## Database Schema

### User (managed by Better Auth)
- id: UUID (Primary Key)
- email: String (Unique)
- name: String
- createdAt: DateTime

### Task
- id: UUID (Primary Key)
- title: String (Required)
- description: String
- completed: Boolean (Default: false)
- priority: String (Enum: low, medium, high)
- tags: JSON
- dueDate: DateTime
- userId: UUID (Foreign Key to User)
- createdAt: DateTime
- updatedAt: DateTime