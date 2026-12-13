
from pydantic import BaseModel
from datetime import date
from typing import Optional


# Schema for creating a task
class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    priority: str = "Medium"
    status: str = "Pending"
    due_date: Optional[date] = None


# Schema for displaying a task
class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    priority: str
    status: str
    due_date: Optional[date] = None

    class Config:
        from_attributes = True


# Schema for updating only selected task fields
class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    priority: Optional[str] = None
    status: Optional[str] = None
    due_date: Optional[date] = None
