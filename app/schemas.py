from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class UserCreate(BaseModel):
    name: str
    email: str
    role: Optional[str] = "member"

class ProjectCreate(BaseModel):
    name: str
    description: Optional[str] = None
    end_date: Optional[datetime] = None

class TaskCreate(BaseModel):
    project_id: int
    title: str
    description: Optional[str] = None
    assigned_to: Optional[int] = None
    status: Optional[str] = "todo"
    due_date: Optional[datetime] = None

class CommentCreate(BaseModel):
    task_id: int
    user_id: int
    content: str
