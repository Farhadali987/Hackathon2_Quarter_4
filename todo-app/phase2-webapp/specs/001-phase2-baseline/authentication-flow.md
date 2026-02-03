# Authentication Flow for Todo App Phase II

## Overview
The authentication flow for the Todo App Phase II uses Better Auth to handle user registration, login, and session management. JWT tokens are used for stateless authentication between the frontend and backend.

## Registration Flow

### 1. User Accesses Registration Page
- User navigates to `/signup` page
- Registration form is displayed with fields for email and password

### 2. User Submits Registration Form
- User enters email and password
- Frontend validates input format (email format, password strength)
- If validation passes, form data is sent to `/api/auth/register` endpoint

### 3. Backend Processes Registration Request
- Backend receives registration request
- Validates input data again on the server side
- Checks if email already exists in the database
- If email is unique and valid, creates a new user record
- Generates JWT token for the new user
- Stores JWT token in HTTP-only cookie for security

### 4. Backend Responds to Registration Request
- Returns success response with user information
- Frontend receives response and redirects user to dashboard (`/dashboard`)

### 5. Error Handling
- If email already exists, returns 409 Conflict error
- If validation fails, returns 400 Bad Request with error details
- Frontend displays appropriate error messages to user

## Login Flow

### 1. User Accesses Login Page
- User navigates to `/signin` page
- Login form is displayed with fields for email and password

### 2. User Submits Login Form
- User enters email and password
- Frontend validates input format
- If validation passes, credentials are sent to `/api/auth/login` endpoint

### 3. Backend Processes Login Request
- Backend receives login request
- Validates input data on the server side
- Finds user by email in the database
- Verifies password using bcrypt hashing
- If credentials are valid, generates new JWT token
- Stores JWT token in HTTP-only cookie

### 4. Backend Responds to Login Request
- Returns success response with user information
- Frontend receives response and redirects user to dashboard (`/dashboard`)

### 5. Error Handling
- If credentials are invalid, returns 401 Unauthorized error
- If validation fails, returns 400 Bad Request with error details
- Frontend displays appropriate error messages to user

## Session Management Flow

### 1. Token Storage
- JWT token is stored in HTTP-only cookie for security
- Cookie is configured with secure, httpOnly, and sameSite attributes
- Token contains user ID and expiration time

### 2. Protected Route Access
- When user accesses protected routes (e.g., `/dashboard`, `/tasks`)
- Frontend checks for valid session using `/api/auth/me` endpoint
- Backend verifies JWT token from cookie
- If token is valid, grants access to protected content
- If token is invalid or expired, redirects to login page

### 3. API Request Authentication
- For API requests to protected endpoints (e.g., `/api/todos`)
- Frontend includes JWT token in Authorization header
- Backend middleware verifies JWT token
- If token is valid, processes the request
- If token is invalid or expired, returns 401 Unauthorized

### 4. Token Refresh
- If token is close to expiration, frontend automatically refreshes it
- Uses a refresh token mechanism if implemented by Better Auth
- If refresh fails, user is redirected to login page

## Logout Flow

### 1. User Initiates Logout
- User clicks logout button on the UI
- Frontend sends request to `/api/auth/logout` endpoint

### 2. Backend Processes Logout Request
- Backend receives logout request
- Invalidates the current JWT token
- Clears the authentication cookie
- Returns success response

### 3. Frontend Handles Logout Response
- Frontend receives logout success response
- Clears any client-side user data
- Redirects user to login page (`/signin`)

## JWT Token Structure

### Payload
```json
{
  "userId": "user-uuid",
  "email": "user@example.com",
  "iat": 1678886400,
  "exp": 1678972800
}
```

### Claims
- `userId`: Unique identifier for the user
- `email`: User's email address
- `iat`: Issued at timestamp
- `exp`: Expiration timestamp

## Security Considerations

### 1. Token Security
- JWT tokens are stored in HTTP-only cookies to prevent XSS attacks
- Tokens have a reasonable expiration time (e.g., 7 days)
- Tokens are signed with a strong secret key
- Secure flag is set for HTTPS environments

### 2. Password Security
- Passwords are hashed using bcrypt with appropriate salt
- Password strength requirements are enforced
- Passwords are never stored in plain text

### 3. Rate Limiting
- Authentication endpoints are protected with rate limiting
- Prevents brute force attacks on login/registration
- Temporary lockout after multiple failed attempts

### 4. Input Validation
- All inputs are validated both on frontend and backend
- Sanitization is performed to prevent injection attacks
- Email format validation is enforced

## Error Handling

### 1. Registration Errors
- Email already exists: Return 409 Conflict
- Invalid email format: Return 400 Bad Request
- Weak password: Return 400 Bad Request
- Server error: Return 500 Internal Server Error

### 2. Login Errors
- Invalid credentials: Return 401 Unauthorized
- Account locked: Return 401 Unauthorized with lockout message
- Server error: Return 500 Internal Server Error

### 3. Session Errors
- Invalid/expired token: Return 401 Unauthorized
- Token tampering: Return 401 Unauthorized
- Server error: Return 500 Internal Server Error

## Integration with Better Auth

### 1. Configuration
- Better Auth is configured with appropriate providers
- JWT settings are configured with proper expiration and signing
- Database adapter is configured for user storage

### 2. Middleware Integration
- Better Auth middleware is integrated with Next.js API routes
- Authentication state is accessible in both API routes and pages
- Session management is handled automatically by Better Auth

### 3. Client-Side Integration
- Better Auth client-side library is used in frontend components
- Session state is managed by Better Auth's React hooks
- Automatic token refresh is handled by Better Auth