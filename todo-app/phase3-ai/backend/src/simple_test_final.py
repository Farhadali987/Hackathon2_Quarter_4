from sqlmodel import SQLModel, Field
import uuid

# Simple test to see if the issue is with the field definition
class SimpleTest(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    name: str = Field(nullable=False)

try:
    obj = SimpleTest(name="test")
    print("Simple test worked:", obj)
except Exception as e:
    print("Error with simple test:", e)
    
    # Try with sa_column_kwargs
    try:
        from sqlmodel import SQLModel, Field
        from sqlalchemy import Column as SAColumn, String
        
        class SimpleTest2(SQLModel, table=True):
            id: uuid.UUID = Field(default_factory=uuid.uuid4, sa_column_kwargs={"primary_key": True})
            name: str = Field(sa_column_kwargs={"nullable": False})
        
        obj2 = SimpleTest2(name="test2")
        print("Simple test 2 worked:", obj2)
    except Exception as e2:
        print("Error with simple test 2:", e2)