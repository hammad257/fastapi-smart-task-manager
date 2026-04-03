from typing import List, Optional

from sqlalchemy import func
from sqlmodel import Session, select

from api.models.task import Task
from api.schemas.task import TaskCreate, TaskUpdate


def create_task(db: Session, data: TaskCreate) -> Task:
    task = Task(**data.model_dump())
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def get_task(db: Session, task_id: int) -> Optional[Task]:
    return db.get(Task, task_id)


def list_tasks(
    db: Session, workspace_id: Optional[int] = None
) -> List[Task]:
    stmt = select(Task).order_by(Task.id)
    if workspace_id is not None:
        stmt = stmt.where(Task.workspace_id == workspace_id)
    return list(db.exec(stmt))


def search_tasks_by_title(db: Session, q: str) -> List[Task]:
    q_lower = q.lower()
    pattern = f"%{q_lower}%"
    stmt = (
        select(Task)
        .where(func.lower(Task.title).like(pattern))
        .order_by(Task.id)
    )
    return list(db.exec(stmt))


def update_task(db: Session, task: Task, data: TaskUpdate) -> Task:
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(task, key, value)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, task_id: int) -> bool:
    task = db.get(Task, task_id)
    if task is None:
        return False
    db.delete(task)
    db.commit()
    return True


def _count_tasks(db: Session, *criteria) -> int:
    stmt = select(func.count()).select_from(Task)
    if criteria:
        stmt = stmt.where(*criteria)
    row = db.exec(stmt).first()
    if row is None:
        return 0
    if isinstance(row, (int, float)):
        return int(row)
    return int(row[0])


def count_tasks_by_status(db: Session) -> tuple[int, int, int]:
    total = _count_tasks(db)
    completed = _count_tasks(db, Task.status == "completed")
    pending = _count_tasks(db, Task.status == "pending")
    return total, completed, pending
