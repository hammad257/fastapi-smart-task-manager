from pydantic import BaseModel, Field


class AnalyticsSummary(BaseModel):
    total_tasks: int = Field(ge=0)
    completed_tasks: int = Field(ge=0)
    pending_tasks: int = Field(ge=0)
