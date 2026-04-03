from datetime import datetime, timezone
from typing import TYPE_CHECKING, Optional

from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from api.models.task import Task


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)


class ActivityLog(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    action: str = Field(index=True)
    task_id: int = Field(foreign_key="task.id", index=True)
    created_at: datetime = Field(default_factory=_utc_now, index=True)

    task: Optional["Task"] = Relationship(back_populates="activity_logs")
