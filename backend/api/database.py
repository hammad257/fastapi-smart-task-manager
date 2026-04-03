from sqlmodel import Session, SQLModel, create_engine

from api.config import settings
from api.models import ActivityLog, Task, Workspace  # noqa: F401 — register tables
from api.crud import task as task_crud
from api.crud import workspace as workspace_crud
from api.schemas.task import TaskCreate
from api.schemas.workspace import WorkspaceCreate

engine = create_engine(settings.DATABASE_URI, echo=False)


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


def get_db():
    with Session(engine) as session:
        yield session


def seed_sample_data(db: Session) -> None:
    """Idempotent demo seed when the database is empty."""
    if workspace_crud.list_workspaces(db):
        return
    ws = workspace_crud.create_workspace(
        db,
        WorkspaceCreate(
            name="Default workspace",
            description="Sample workspace for local development",
        ),
    )
    task_crud.create_task(
        db,
        TaskCreate(
            title="Welcome — create your first task",
            status="pending",
            workspace_id=ws.id,
        ),
    )
    task_crud.create_task(
        db,
        TaskCreate(
            title="Review analytics dashboard",
            status="completed",
            workspace_id=ws.id,
        ),
    )
