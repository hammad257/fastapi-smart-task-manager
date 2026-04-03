from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlmodel import Session

from api.crud import task as task_crud
from api.crud import workspace as workspace_crud
from api.deps import get_db
from api.schemas.task import TaskCreate, TaskRead, TaskUpdate
from api.services.activity import log_task_action

router = APIRouter()


def _require_workspace(db: Session, workspace_id: int) -> None:
    if workspace_crud.get_workspace(db, workspace_id) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workspace not found",
        )


@router.get(
    "/search",
    response_model=list[TaskRead],
)
def search_tasks(
    q: str = Query(..., min_length=1, description="Case-insensitive title search"),
    db: Session = Depends(get_db),
):
    return task_crud.search_tasks_by_title(db, q)


@router.post(
    "",
    response_model=TaskRead,
    status_code=status.HTTP_201_CREATED,
)
def create_task(payload: TaskCreate, db: Session = Depends(get_db)):
    _require_workspace(db, payload.workspace_id)
    task = task_crud.create_task(db, payload)
    log_task_action(db, action="task_created", task_id=task.id)
    return task


@router.get("", response_model=list[TaskRead])
def list_tasks(
    workspace_id: int | None = Query(
        default=None,
        description="Filter tasks by workspace",
    ),
    db: Session = Depends(get_db),
):
    if workspace_id is not None:
        _require_workspace(db, workspace_id)
    return task_crud.list_tasks(db, workspace_id=workspace_id)


@router.get("/{task_id}", response_model=TaskRead)
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = task_crud.get_task(db, task_id)
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )
    return task


@router.put("/{task_id}", response_model=TaskRead)
def update_task(
    task_id: int,
    payload: TaskUpdate,
    db: Session = Depends(get_db),
):
    task = task_crud.get_task(db, task_id)
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )
    if payload.workspace_id is not None:
        _require_workspace(db, payload.workspace_id)
    updated = task_crud.update_task(db, task, payload)
    log_task_action(db, action="task_updated", task_id=updated.id)
    return updated


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    if not task_crud.delete_task(db, task_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )
