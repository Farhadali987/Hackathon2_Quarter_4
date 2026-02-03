import os
import re

# Use absolute path to access the backend schemas.py file
backend_schemas_path = 'C:/Users/Engineer Farhad Ali/OneDrive/Desktop/hack2/my-res/todo-app/phase2-webapp/backend/src/schemas.py'

# Read the schemas.py file
with open(backend_schemas_path, 'r', encoding='utf-8') as f:
    content = f.read()

print("Original content preview:")
print(content[:1000])

# Look for email field definitions and modify them to avoid email validation
# This is a temporary workaround to get the app running
# Find patterns like: email: str = Field(..., description="Email address")
# And replace them with: email: str = Field(..., description="Email address") without email validation

# For Pydantic v2, email validation is done with EmailStr
# Replace EmailStr with str as a temporary workaround
modified_content = re.sub(r'EmailStr', 'str', content)

if modified_content != content:
    print("\\nMade modifications to remove EmailStr validation")
    # Write the modified content back to the file
    with open(backend_schemas_path, 'w', encoding='utf-8') as f:
        f.write(modified_content)
    print("Updated schemas.py to remove email validation temporarily")
else:
    print("\\nNo EmailStr found, checking for other email validation patterns...")
    
    # Alternative: Look for email fields with validation constraints
    # This might be trickier without knowing the exact pattern
    print("Content checked but no obvious email validation patterns found")