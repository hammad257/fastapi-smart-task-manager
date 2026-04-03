from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlmodel import Session

from api.crud import activity_log as activity_crud
from api.crud import task as task_crud
from api.deps import get_db
from api.schemas.activity import ActivityLogCreate, ActivityLogRead

router = APIRouter()


@router.get("", response_model=list[ActivityLogRead])
def list_activity_logs(
    task_id: int | None = Query(default=None, description="Filter by task"),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
):
    if task_id is not None and task_crud.get_task(db, task_id) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )
    return activity_crud.list_activity_logs(
        db, task_id=task_id, skip=skip, limit=limit
    )


@router.post(
    "",
    response_model=ActivityLogRead,
    status_code=status.HTTP_201_CREATED,
)
def create_activity_log(payload: ActivityLogCreate, db: Session = Depends(get_db)):
    if task_crud.get_task(db, payload.task_id) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )
    return activity_crud.create_activity_log(db, payload)
