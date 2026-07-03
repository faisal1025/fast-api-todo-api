from pydantic import BaseModel, ConfigDict

class Todo(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str
    completed: bool

class TodoRequest(BaseModel):
    title: str
    description: str
    completed: bool = False
