from typing import Optional
from fastapi import FastAPI, HTTPException
from uuid import UUID
from app.schemas import TaskCreate, TaskUpdate, TaskResponse, TaskListResponse, TaskStatus
from app.services import TaskService
from app.storage import InMemoryTaskStorage

app = FastAPI(
    title="Менеджер задач",
    description="API для управления задачами",
    version="1.0.0",
)


storage = InMemoryTaskStorage()
task_service = TaskService(storage)


@app.post("/tasks/", response_model=TaskResponse, status_code=201)
async def create_task(task_create: TaskCreate) -> TaskResponse:
    task = task_service.create_task(task_create)
    return TaskResponse(**task.to_dict())


@app.get("/tasks/{task_id}", response_model=TaskResponse)
async def get_task(task_id: UUID) -> TaskResponse:
    task = task_service.get_task_by_id(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    return TaskResponse(**task.to_dict())


@app.get("/tasks/", response_model=TaskListResponse)
async def get_tasks(status: Optional[TaskStatus] = None) -> TaskListResponse:
    tasks = task_service.get_all_tasks(status)
    task_responses = [TaskResponse(**task.to_dict()) for task in tasks]
    return TaskListResponse(tasks=task_responses, total=len(task_responses))


@app.put("/tasks/{task_id}", response_model=TaskResponse)
async def update_task(task_id: UUID, task_update: TaskUpdate) -> TaskResponse:
    task = task_service.update_task(task_id, task_update)
    if task is None:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    return TaskResponse(**task.to_dict())


@app.delete("/tasks/{task_id}", status_code=204)
async def delete_task(task_id: UUID) -> None:
    deleted = task_service.delete_task(task_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Задача не найдена")


@app.delete("/test/clear", status_code=204) # чистка хранилища для тестов
async def clear_storage() -> None:
    storage.clear()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)