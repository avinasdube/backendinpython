from pydantic import BaseModel
from typing import Optional

# model to create a new todo
class TodoCreate(BaseModel):
    title: str
    description: str

# model for sending todo as a response
class TodoResponse(BaseModel):
    id: str
    title: str
    description: str
    completed: bool

# model for updating an existing todo
class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None
