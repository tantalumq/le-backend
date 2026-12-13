from fastapi import APIRouter

from schemas import TaskCreate, TaskResponse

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
    pass


@router.get("/{task_id}")
def get_task_by_id():
    pass


@router.put("/{task_id}")
def update_task():
    pass


@router.delete("/{task_id}")
def delete_task():
    pass


@router.get("/status/{status}")
def get_tasks_by_status():
    pass
