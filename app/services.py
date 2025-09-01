from typing import List, Optional, Dict, Any
from uuid import UUID
from app.models import Task
from app.schemas import TaskCreate, TaskUpdate, TaskStatus
from app.storage import InMemoryTaskStorage


class TaskService:

    def __init__(self, storage: InMemoryTaskStorage) -> None:
        self._storage = storage

    def create_task(self, task_create: TaskCreate) -> Task:
        task = Task(
            title=task_create.title,
            description=task_create.description
        )
        return self._storage.create(task)

    def get_task_by_id(self, task_id: UUID) -> Optional[Task]:
        return self._storage.get_by_id(task_id)

    def get_all_tasks(self, status: Optional[TaskStatus] = None) -> List[Task]:
        return self._storage.get_all(status)

    def update_task(self, task_id: UUID, task_update: TaskUpdate) -> Optional[Task]:
        update_data: Dict[str, Any] = {}

        if task_update.title is not None:
            update_data["title"] = task_update.title
        if task_update.description is not None:
            update_data["description"] = task_update.description
        if task_update.status is not None:
            update_data["status"] = task_update.status

        if not update_data:
            return self._storage.get_by_id(task_id)

        return self._storage.update(task_id, update_data)

    def delete_task(self, task_id: UUID) -> bool:
        return self._storage.delete(task_id)

    def task_exists(self, task_id: UUID) -> bool:
        return self._storage.get_by_id(task_id) is not None