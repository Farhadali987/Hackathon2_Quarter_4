# Let's try the approach recommended for SQLModel with Pydantic 1.x
from sqlmodel import SQLModel, Field
import uuid
from datetime import datetime

# Correct approach for SQLModel with Pydantic 1.x
class SimpleTodo(SQLModel, table=True):
    __tablename__ = "todos"
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    title: str = Field(nullable=False, max_length=255)
    created_at: datetime = Field(default_factory=datetime.utcnow)

try:
    # Create an instance
    todo = SimpleTodo(title="Test")
    print("Simple model works:", todo)
except Exception as e:
    print("Error with simple model:", e)
    print("Trying alternative approach...")
    
    # Alternative approach - maybe the issue is with the import order
    try:
        import uuid
        from datetime import datetime
        from typing import Optional
        from sqlmodel import SQLModel, Field, Session, SQLModel, create_engine, select
        
        class SimpleTodo2(SQLModel, table=True):
            __tablename__ = "todos2"
            id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
            title: str = Field(nullable=False, max_length=255)
            
        todo2 = SimpleTodo2(title="Test2")
        print("Simple model 2 works:", todo2)
    except Exception as e2:
        print("Error with simple model 2:", e2)
        print("Let's try to see what version of SQLModel we have...")
        
        import sqlmodel
        print(f"SQLModel version: {sqlmodel.__version__}")
        
        import pydantic
        print(f"Pydantic version: {pydantic.__version__}")