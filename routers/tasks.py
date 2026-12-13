from typing import Literal
from fastapi import APIRouter, HTTPException

from schemas import TaskCreate, TaskResponse, Status

router = APIRouter(prefix="/tasks")

tasks_db: dict[int, TaskResponse] = {}
next_id: int = 0


@router.post("/", response_model=TaskResponse)
def create_task(payload: TaskCreate):
    global next_id
    task = TaskResponse(id=next_id, **payload.model_dump())
    tasks_db[next_id] = task
    next_id += 1
    return task


@router.get("/")
def get_all_tasks():
    return list(tasks_db.values())


@router.get("/{task_id}")
def get_task_by_id(task_id: int):
    if task_id not in tasks_db:
        raise HTTPException(status_code=404)
    return tasks_db[task_id]


@router.put("/{task_id}")
def update_task(task_id: int, payload: TaskCreate):
    if task_id not in tasks_db:
        raise HTTPException(status_code=404)
    task = TaskResponse(id=task_id, **payload.model_dump())
    tasks_db[task_id] = task
    return task


@router.delete("/{task_id}")
def delete_task(task_id: int):
    if task_id not in tasks_db:
        raise HTTPException(status_code=404)
    tasks_db.pop(task_id)


@router.get("/status/{status}")
def get_tasks_by_status(status: Status):
    return [task for task in tasks_db.values() if task.status == status]
