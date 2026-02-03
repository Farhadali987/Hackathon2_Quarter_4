# Verification Steps for Todo App UI

## Pre-startup Checks
- [ ] Confirm backend is running on http://localhost:8000
- [ ] Confirm frontend development server can start without errors
- [ ] Verify environment variables are properly set:
  - NEXT_PUBLIC_API_URL=http://localhost:8000
  - NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:8000

## Startup Process
1. Clear Next.js cache: `rmdir /s /q .next` (Windows) or `rm -rf .next` (Unix)
2. Start backend server: `cd backend && python run_server.py`
3. Start frontend server: `cd frontend && npm run dev:win`

## UI Verification Checklist
- [ ] Homepage loads correctly with hero section and features
- [ ] Navigation works (Sign Up/Sign In buttons)
- [ ] Authentication flow works (sign up, sign in, profile access)
- [ ] Dashboard displays properly after login
- [ ] Task creation form is accessible and functional
- [ ] Existing tasks display correctly in the task list
- [ ] Task completion toggles work
- [ ] Task deletion works properly
- [ ] Responsive design works on different screen sizes
- [ ] API calls to backend are successful (check Network tab)

## Common UI Issues to Check
- [ ] No JavaScript errors in browser console
- [ ] Proper error handling for failed API calls
- [ ] Loading states are displayed appropriately
- [ ] Form validation works correctly
- [ ] Authentication state persists properly
- [ ] Protected routes redirect unauthenticated users

## API Integration Verification
- [ ] GET /api/todos returns user's tasks only
- [ ] POST /api/todos creates new tasks successfully
- [ ] PUT /api/todos/{id} updates tasks properly
- [ ] DELETE /api/todos/{id} removes tasks correctly
- [ ] Authentication endpoints work as expected

## Windows-Specific Verification
- [ ] No symbolic link errors during compilation
- [ ] Hot reloading works properly
- [ ] File watching functions correctly
- [ ] Build process completes without errors