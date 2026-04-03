from fastapi import APIRouter, Depends
from sqlmodel import Session

from api.crud import task as task_crud
from api.deps import get_db
from api.schemas.analytics import AnalyticsSummary

router = APIRouter()


@router.get("", response_model=AnalyticsSummary)
def get_analytics(db: Session = Depends(get_db)):
    total, completed, pending = task_crud.count_tasks_by_status(db)
    return AnalyticsSummary(
        total_tasks=total,
        completed_tasks=completed,
        pending_tasks=pending,
    )
