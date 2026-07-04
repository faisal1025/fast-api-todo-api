from pydantic import BaseModel, ConfigDict
from datetime import datetime, timezone

class Todo(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str
    dueDate: datetime
    completed: bool
    createdAt: datetime

class TodoRequest(BaseModel):
    title: str
    description: str
    dueDate: datetime
    completed: bool = False
