from uuid import UUID, uuid4
from datetime import datetime
from typing import Optional
from app.schemas import TaskStatus


class Task:

    def __init__(
            self,
            title: str,
            description: str,
            task_id: Optional[UUID] = None,
            status: TaskStatus = TaskStatus.CREATED,
            created_at: Optional[datetime] = None,
            updated_at: Optional[datetime] = None,
    ) -> None:
        self.id: UUID = task_id or uuid4()
        self.title: str = title
        self.description: str = description
        self.status: TaskStatus = status
        self.created_at: datetime = created_at or datetime.now()
        self.updated_at: datetime = updated_at or datetime.now()

    def update_timestamp(self) -> None:
        self.updated_at = datetime.now()

    def to_dict(self) -> dict:
        return {
            "id": str(self.id),
            "title": self.title,
            "description": self.description,
            "status": self.status.value,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }