from typing import List, Optional

from sqlmodel import Session, select

from api.models.activity_log import ActivityLog
from api.schemas.activity import ActivityLogCreate


def create_activity_log(db: Session, data: ActivityLogCreate) -> ActivityLog:
    log = ActivityLog(**data.model_dump())
    db.add(log)
    db.commit()
    db.refresh(log)
    return log


def list_activity_logs(
    db: Session,
    task_id: Optional[int] = None,
    skip: int = 0,
    limit: int = 100,
) -> List[ActivityLog]:
    stmt = select(ActivityLog).order_by(ActivityLog.created_at.desc())
    if task_id is not None:
        stmt = stmt.where(ActivityLog.task_id == task_id)
    stmt = stmt.offset(skip).limit(limit)
    return list(db.exec(stmt))
