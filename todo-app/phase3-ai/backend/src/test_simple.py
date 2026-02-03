from sqlmodel import SQLModel, Field
import uuid

# Test a simple model
class SimpleTodo(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    title: str = Field(nullable=False, max_length=255)

try:
    todo = SimpleTodo(title="Test")
    print("Simple model works:", todo)
except Exception as e:
    print("Error with simple model:", e)
    
    # Try alternative approach
    try:
        from sqlmodel import create_engine
        from sqlalchemy import create_engine as sqla_create_engine
        
        print("SQLModel imports successfully")
    except Exception as e2:
        print("Error importing SQLModel:", e2)