import os

# Use absolute path to access the backend schemas.py file
backend_schemas_path = 'C:/Users/Engineer Farhad Ali/OneDrive/Desktop/hack2/my-res/todo-app/phase2-webapp/backend/src/schemas.py'

# Read the schemas.py file
with open(backend_schemas_path, 'r', encoding='utf-8') as f:
    content = f.read()

print("Original import line:")
for i, line in enumerate(content.split('\n')):
    if 'from pydantic import' in line:
        print(f"{i+1}: {line}")

# Fix the import statement by removing 'str' which doesn't exist in pydantic
fixed_content = content.replace(
    'from pydantic import BaseModel, str, field_validator',
    'from pydantic import BaseModel, field_validator'
)

# Also need to make sure EmailStr is properly imported if it's used
if 'EmailStr' in content and 'EmailStr' not in fixed_content:
    if 'from pydantic import BaseModel, field_validator' in fixed_content:
        fixed_content = fixed_content.replace(
            'from pydantic import BaseModel, field_validator',
            'from pydantic import BaseModel, EmailStr, field_validator'
        )
    elif 'from pydantic import' in fixed_content:
        # If there are other imports, add EmailStr
        fixed_content = fixed_content.replace(
            'from pydantic import BaseModel',
            'from pydantic import BaseModel, EmailStr'
        )
        fixed_content = fixed_content.replace(
            'from pydantic import BaseModel, field_validator',
            'from pydantic import BaseModel, EmailStr, field_validator'
        )

# Write the fixed content back to the file
with open(backend_schemas_path, 'w', encoding='utf-8') as f:
    f.write(fixed_content)

print("\nFixed the import statement in schemas.py")
print("Removed incorrect 'str' import from pydantic")