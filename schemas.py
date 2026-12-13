from typing import Literal

from pydantic import BaseModel, Field

type Status = Literal["todo", "in_progress", "done"]


class TaskBase(BaseModel):
    title: str = Field(default=..., min_length=3, max_length=100)
    description: str | None = Field(default=None, max_length=500)
    status: Status = "todo"
    priority: Literal["low", "medium", "high"]
    is_completed: bool = False


class TaskCreate(TaskBase):
    pass


class TaskUpdate(TaskBase):
    pass


class TaskResponse(TaskBase):
    id: int
