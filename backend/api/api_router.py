from fastapi import APIRouter, Depends
from fastapi_limiter.depends import RateLimiter

from api.routes import activity, analytics, task, workspace

api_router = APIRouter()


@api_router.get(
    "/rate_limit",
    dependencies=[Depends(RateLimiter(times=2, seconds=5))],
    tags=["Health"],
)
def rate_limit_probe():
    return {"message": "Rate-limited endpoint (2 requests / 5 seconds)"}


api_router.include_router(
    workspace.router,
    prefix="/workspaces",
    tags=["Workspaces"],
)
api_router.include_router(
    task.router,
    prefix="/tasks",
    tags=["Tasks"],
)
api_router.include_router(
    activity.router,
    prefix="/activity",
    tags=["Activity"],
)
api_router.include_router(
    analytics.router,
    prefix="/analytics",
    tags=["Analytics"],
)
