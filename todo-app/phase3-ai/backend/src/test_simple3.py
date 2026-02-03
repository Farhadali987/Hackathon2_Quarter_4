from sqlmodel import SQLModel, Field
import uuid
from datetime import datetime

# Test a simple model with direct assignment
class SimpleTodo(SQLModel, table=True):
    id: uuid.UUID = Field(primary_key=True)
    title: str = Field(nullable=False, max_length=255)
    created_at: datetime = Field(default_factory=datetime.utcnow)

try:
    # Need to provide the id when creating the object
    todo = SimpleTodo(id=uuid.uuid4(), title="Test")
    print("Simple model works:", todo)
except Exception as e:
    print("Error with simple model:", e)
    
    # Try defining the model differently
    try:
        class SimpleTodo2(SQLModel, table=True):
            __tablename__ = "todos"
            id: uuid.UUID = Field(default=uuid.uuid4, primary_key=True)
            title: str = Field(nullable=False, max_length=255)
        
        # This might work differently
        print("Simple model 2 defined successfully")
    except Exception as e2:
        print("Error defining simple model 2:", e2)