from sqlmodel import SQLModel, Field
import uuid

class SimpleTodo(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    title: str = Field(nullable=False, max_length=255)

try:
    todo = SimpleTodo(title="Test")
    print("Simple model works:", todo)
except Exception as e:
    print("Error with simple model:", e)