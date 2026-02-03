# Troubleshooting Guide for Windows

## Common Issues and Solutions

### 1. EINVAL: invalid argument, readlink Error

**Problem**: Next.js throws an error related to symbolic links on Windows.

**Solution**:
- Clear the `.next` directory: `rmdir /s /q .next`
- Restart the development server
- Ensure your `next.config.js` includes the Windows-specific configuration:
  ```javascript
  const nextConfig = {
    experimental: {
      windows: true,
    },
    // ... rest of your config
  };
  ```

### 2. Permission Errors

**Problem**: Access denied or permission errors when starting the server.

**Solution**:
- Run your command prompt or PowerShell as Administrator
- Check that no other processes are using the same ports (3000 for frontend, 8000 for backend)
- Close any other development servers that might be running

### 3. Port Already in Use

**Problem**: EADDRINUSE error indicating the port is already in use.

**Solution**:
- Find the process using the port:
  ```cmd
  netstat -ano | findstr :3000
  ```
- Kill the process using its PID:
  ```cmd
  taskkill /PID <PID> /F
  ```

### 4. Module Resolution Issues

**Problem**: Import errors or modules not found.

**Solution**:
- Clear the Next.js cache: `rmdir /s /q .next`
- Delete `node_modules` and reinstall: 
  ```cmd
  rmdir /s /q node_modules
  npm install
  ```
- Clear npm cache: `npm cache clean --force`

### 5. Environment Variables Not Loading

**Problem**: Environment variables defined in `.env` files are not accessible.

**Solution**:
- Ensure your `.env` file is in the correct location (usually project root)
- Verify the file is named `.env` (not `.env.local` or similar) and contains the right variables
- Restart the development server after making changes to `.env` files

### 6. Slow Hot Reload

**Problem**: Changes take too long to reflect in the browser.

**Solution**:
- Check your antivirus software - temporarily disable real-time scanning for the project directory
- Ensure you're not running the project from OneDrive or other cloud-synced drives
- Move the project to a local drive if it's currently on a network drive

### 7. Backend Connection Issues

**Problem**: Frontend can't connect to the backend API.

**Solution**:
- Verify the backend is running on the expected port (default: 8000)
- Check that `NEXT_PUBLIC_API_URL` in your frontend `.env` file matches the backend URL
- Ensure both servers are running simultaneously
- Check firewall settings if blocking local connections

## Quick Fixes

### Clean Development Environment
Run these commands in the frontend directory to reset everything:
```cmd
rmdir /s /q .next
rmdir /s /q node_modules
npm install
npm run dev
```

### Windows Batch Script for Quick Reset
Create a batch file with these commands:
```batch
@echo off
echo Resetting frontend environment...
cd frontend
if exist .next rmdir /s /q .next
if exist node_modules rmdir /s /q node_modules
npm install
npm run dev
```

## Best Practices for Windows Development

1. **Avoid Cloud Synced Drives**: Don't develop directly from OneDrive, Dropbox, or Google Drive as they can interfere with file watching.

2. **Use Local SSD**: Keep your development projects on a local SSD for better performance.

3. **Disable Real-time Scanning**: Temporarily disable real-time scanning for your project directory in antivirus software.

4. **Run as Administrator**: When facing permission issues, run your terminal as administrator.

5. **Check Path Lengths**: Windows has limitations on file path lengths. Keep your project paths reasonably short.

## When to Seek Help

If none of the above solutions work:

1. Check the console for specific error messages
2. Search online for the exact error message
3. Verify your Node.js and npm versions meet the project requirements
4. Consider using Windows Subsystem for Linux (WSL) for a Unix-like development environment
5. Reach out to the team for assistance