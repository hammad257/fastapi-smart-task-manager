from typing import List, Optional

from sqlmodel import Session, select

from api.models.workspace import Workspace
from api.schemas.workspace import WorkspaceCreate, WorkspaceUpdate


def create_workspace(db: Session, data: WorkspaceCreate) -> Workspace:
    workspace = Workspace(**data.model_dump())
    db.add(workspace)
    db.commit()
    db.refresh(workspace)
    return workspace


def get_workspace(db: Session, workspace_id: int) -> Optional[Workspace]:
    return db.get(Workspace, workspace_id)


def list_workspaces(db: Session) -> List[Workspace]:
    return list(db.exec(select(Workspace).order_by(Workspace.id)))


def update_workspace(
    db: Session, workspace: Workspace, data: WorkspaceUpdate
) -> Workspace:
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(workspace, key, value)
    db.add(workspace)
    db.commit()
    db.refresh(workspace)
    return workspace


def delete_workspace(db: Session, workspace_id: int) -> bool:
    workspace = db.get(Workspace, workspace_id)
    if workspace is None:
        return False
    db.delete(workspace)
    db.commit()
    return True
