from sqlmodel import Session

from api.crud.activity_log import create_activity_log
from api.schemas.activity import ActivityLogCreate


def log_task_action(db: Session, *, action: str, task_id: int) -> None:
    create_activity_log(db, ActivityLogCreate(action=action, task_id=task_id))
