
from datetime import date, datetime
from pydantic import BaseModel, ConfigDict, Field


# Data required when creating a task
class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=150)
    description: str | None = None
    subject: str = Field(..., min_length=1, max_length=100)
    priority: str = "Medium"
    status: str = "Pending"
    due_date: date


# Data allowed when updating a task
class TaskUpdate(BaseModel):
    title: str | None = Field(None, min_length=1, max_length=150)
    description: str | None = None
    subject: str | None = Field(None, min_length=1, max_length=100)
    priority: str | None = None
    status: str | None = None
    due_date: date | None = None


# Data returned by the API
class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None
    subject: str
    priority: str
    status: str
    due_date: date
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
