from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class ActivityLogCreate(BaseModel):
    action: str = Field(..., min_length=1, max_length=128)
    task_id: int = Field(..., ge=1)


class ActivityLogRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    action: str
    task_id: int
    created_at: datetime
