from typing import Dict, List, Optional
from uuid import UUID
from app.models import Task
from app.schemas import TaskStatus


class InMemoryTaskStorage:

    def __init__(self) -> None:
        self._tasks: Dict[UUID, Task] = {}

    def create(self, task: Task) -> Task:
        self._tasks[task.id] = task
        return task

    def get_by_id(self, task_id: UUID) -> Optional[Task]:
        return self._tasks.get(task_id)

    def get_all(self, status: Optional[TaskStatus] = None) -> List[Task]:
        tasks = list(self._tasks.values())
        if status is not None:
            tasks = [task for task in tasks if task.status == status]
        return tasks

    def update(self, task_id: UUID, task_data: dict) -> Optional[Task]:
        task = self._tasks.get(task_id)
        if task is None:
            return None

        if "title" in task_data:
            task.title = task_data["title"]
        if "description" in task_data:
            task.description = task_data["description"]
        if "status" in task_data:
            task.status = task_data["status"]

        task.update_timestamp()
        return task

    def delete(self, task_id: UUID) -> bool:
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def count(self) -> int:
        return len(self._tasks)

    def clear(self) -> None:
        self._tasks.clear()