from fastapi import APIRouter

router = APIRouter(prefix="/tasks")

tasks_db: list[dict] = []


@router.post("/")
def create_task(
    title: str, description: str, status: str, priority: str, is_completed: bool
):
    new_task = {
        "id": len(tasks_db) + 1,
        "title": title,
        "description": description,
        "status": status,
        "priority": priority,
        "is_completed": is_completed,
    }
    tasks_db.append(new_task)
    return new_task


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
