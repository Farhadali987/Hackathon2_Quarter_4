# Backend Startup Issue - Windows + OneDrive

## Problem Identified

The `--reload` flag in uvicorn causes multiprocessing issues on Windows, especially in OneDrive-synced folders. The error occurs because:

1. **Multiprocessing on Windows**: The `--reload` flag spawns a new process using multiprocessing
2. **OneDrive Interference**: OneDrive file syncing interferes with the process spawning
3. **Import Resolution**: The child process can't properly resolve the relative imports

## Evidence

Running **without** `--reload` works fine:
```bash
uvicorn src.main:app --host 0.0.0.0 --port 8000
# ✅ Works: INFO: Started server process [17520]
```

Running **with** `--reload` fails:
```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
# ❌ Fails: ImportError in SpawnProcess
```

## Solutions

### Solution 1: Run Without Reload (Recommended for Now)

**Command:**
```bash
cd C:\Users\Engineer Farhad Ali\OneDrive\Desktop\hack2\my-res\todo-app\phase2-webapp\backend
uvicorn src.main:app --host 0.0.0.0 --port 8000
```

**Or use the batch file:**
```bash
cd C:\Users\Engineer Farhad Ali\OneDrive\Desktop\hack2\my-res\todo-app\phase2-webapp\backend
start-backend.bat
```

**Pros:**
- ✅ Works immediately
- ✅ Stable and reliable
- ✅ No configuration needed

**Cons:**
- ❌ No auto-reload on code changes
- ❌ Must manually restart server after changes

### Solution 2: Use Watchfiles Instead of Multiprocessing

Install watchfiles:
```bash
pip install watchfiles
```

Then run with watchfiles:
```bash
uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload --reload-dir src
```

This uses file watching instead of multiprocessing.

### Solution 3: Move Project Outside OneDrive (Best Long-term)

Move your project to a non-OneDrive location:

```powershell
# Create projects folder
mkdir C:\Projects

# Copy project
xcopy "C:\Users\Engineer Farhad Ali\OneDrive\Desktop\hack2\my-res\todo-app" "C:\Projects\todo-app" /E /I /H /Y

# Work from new location
cd C:\Projects\todo-app\phase2-webapp\backend
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

**Pros:**
- ✅ All features work (including --reload)
- ✅ Better performance
- ✅ No OneDrive sync conflicts

**Cons:**
- ❌ Requires moving files
- ❌ Need to update paths

### Solution 4: Use Python's -m Flag

```bash
cd C:\Users\Engineer Farhad Ali\OneDrive\Desktop\hack2\my-res\todo-app\phase2-webapp\backend
python -m uvicorn src.main:app --host 0.0.0.0 --port 8000
```

This sometimes helps with import resolution.

## Recommended Workflow

**For Development (Quick Start):**
1. Use `start-backend.bat` (no reload)
2. Manually restart when you make changes
3. This is stable and works immediately

**For Active Development (Better Experience):**
1. Install watchfiles: `pip install watchfiles`
2. Use: `uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload --reload-dir src`
3. Get auto-reload without multiprocessing issues

**For Production-like Setup:**
1. Move project outside OneDrive to `C:\Projects\`
2. Use full reload: `uvicorn src.main:app --reload --host 0.0.0.0 --port 8000`
3. Best performance and all features work

## Current Status

✅ **Backend CAN start successfully** (without --reload)
✅ **All imports are working correctly**
✅ **Database connection is configured**
✅ **Authentication endpoints are ready**

## Next Steps

1. **Start the backend** using one of the solutions above
2. **Keep it running** in a terminal
3. **Test the API** at http://localhost:8000/docs
4. **Test authentication** from the frontend at http://localhost:3000

## Quick Start Commands

**Terminal 1 - Backend:**
```bash
cd C:\Users\Engineer Farhad Ali\OneDrive\Desktop\hack2\my-res\todo-app\phase2-webapp\backend
uvicorn src.main:app --host 0.0.0.0 --port 8000
```

**Terminal 2 - Frontend:**
```bash
cd C:\Users\Engineer Farhad Ali\OneDrive\Desktop\hack2\my-res\todo-app\phase2-webapp\frontend
npm run dev
```

**Browser:**
- Frontend: http://localhost:3000
- Backend API Docs: http://localhost:8000/docs
- Backend Health: http://localhost:8000/health

## Testing

Once both servers are running:

1. **Register**: http://localhost:3000/signup
2. **Login**: http://localhost:3000/signin
3. **Dashboard**: http://localhost:3000/dashboard

The authentication should now work end-to-end!
