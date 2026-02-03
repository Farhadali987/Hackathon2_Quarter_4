from sqlmodel import SQLModel, Field
import uuid

# Test a simple model with lambda
class SimpleTodo(SQLModel, table=True):
    id: uuid.UUID = Field(default=lambda: uuid.uuid4(), primary_key=True)
    title: str = Field(nullable=False, max_length=255)

try:
    todo = SimpleTodo(title="Test")
    print("Simple model works:", todo)
except Exception as e:
    print("Error with simple model:", e)
    
    # Try with just a default value
    try:
        class SimpleTodo2(SQLModel, table=True):
            id: uuid.UUID = Field(default=uuid.uuid4(), primary_key=True)
            title: str = Field(nullable=False, max_length=255)
        
        todo2 = SimpleTodo2(title="Test2")
        print("Simple model 2 works:", todo2)
    except Exception as e2:
        print("Error with simple model 2:", e2)