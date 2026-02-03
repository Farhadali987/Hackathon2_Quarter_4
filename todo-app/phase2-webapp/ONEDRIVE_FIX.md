# OneDrive Symbolic Link Fix for Next.js

## Problem
Next.js creates symbolic links in the `.next` directory, which OneDrive doesn't handle well on Windows. This causes the error:
```
Error: EINVAL: invalid argument, readlink '.next/fallback-build-manifest.json'
```

## Solutions

### Option 1: Exclude .next from OneDrive Sync (Recommended)

1. **Right-click** on the `.next` folder (if it exists)
2. Select **"Always keep on this device"** or **"Free up space"**
3. Then right-click again and select **"Free up space"**
4. This tells OneDrive to ignore this folder

**OR** use PowerShell to exclude it:

```powershell
# Navigate to frontend directory
cd "C:\Users\Engineer Farhad Ali\OneDrive\Desktop\hack2\my-res\todo-app\phase2-webapp\frontend"

# Create .next directory if it doesn't exist
New-Item -ItemType Directory -Force -Path .next

# Set the folder to be excluded from OneDrive sync
attrib +U .next
```

### Option 2: Move Project Outside OneDrive

Move your entire project to a non-OneDrive location:

```powershell
# Example: Move to C:\Projects
xcopy "C:\Users\Engineer Farhad Ali\OneDrive\Desktop\hack2\my-res\todo-app" "C:\Projects\todo-app" /E /I /H /Y

# Then work from the new location
cd C:\Projects\todo-app\phase2-webapp\frontend
npm run dev
```

### Option 3: Use npm run dev:clean (Temporary Fix)

Add this script to your `package.json`:

```json
{
  "scripts": {
    "dev": "next dev",
    "dev:clean": "rd /s /q .next 2>nul & next dev",
    "dev:win": "powershell -Command \"if (Test-Path .next) { Remove-Item -Path .next -Recurse -Force }; next dev\""
  }
}
```

Then run:
```bash
npm run dev:win
```

This deletes `.next` before every start (slower but works).

### Option 4: Disable OneDrive for Development Folder

1. Open **OneDrive Settings**
2. Go to **Account** tab
3. Click **Choose folders**
4. Uncheck the folder containing your project
5. Click **OK**

This stops OneDrive from syncing your development folder entirely.

## Recommended Workflow

For development, it's best to:
1. Keep your code in a **non-OneDrive location** (e.g., `C:\Projects\`)
2. Use **Git** for version control and backup
3. Only sync final releases or documentation to OneDrive

## Testing After Fix

After applying any of the above solutions:

1. **Clean the .next directory:**
   ```bash
   cd frontend
   rd /s /q .next
   ```

2. **Start the dev server:**
   ```bash
   npm run dev
   ```

3. **Verify it works:**
   - Should see: `✓ Ready in [time]`
   - Open: `http://localhost:3000`
   - No EINVAL errors

## Why This Happens

- **OneDrive** syncs files to the cloud
- **Next.js** uses symbolic links for optimization
- **Windows + OneDrive** don't handle symlinks in synced folders well
- Result: Corrupted symlinks that can't be read

## Prevention

Add to `.gitignore` (already done):
```
/.next/
/node_modules/
```

This ensures these folders are never committed to Git and can be safely excluded from OneDrive.
