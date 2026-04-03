from typing import TYPE_CHECKING, List, Optional

from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from api.models.activity_log import ActivityLog
    from api.models.workspace import Workspace


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)


class Task(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(index=True)
    status: str = Field(default="pending", index=True)
    workspace_id: int = Field(foreign_key="workspace.id", index=True)

    workspace: Optional["Workspace"] = Relationship(back_populates="tasks")
    activity_logs: List["ActivityLog"] = Relationship(
        back_populates="task",
        sa_relationship_kwargs={"cascade": "all, delete-orphan"},
    )
