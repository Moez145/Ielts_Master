import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class EvaluationUsageBase(BaseModel):
    usage_type: str = Field(min_length=1, max_length=100)
    units_used: int = Field(default=1, gt=0)
    evaluation_id: uuid.UUID | None = None

    model_config = ConfigDict(from_attributes=True)


# Internal only: written by the evaluation service after a run
class EvaluationUsageCreate(EvaluationUsageBase):
    user_id: uuid.UUID


class EvaluationUsageResponse(EvaluationUsageBase):
    id: uuid.UUID
    user_id: uuid.UUID
    created_at: datetime


# For a "how much have I used" endpoint
class EvaluationUsageSummary(BaseModel):
    usage_type: str
    total_units: int
    period_start: datetime
    period_end: datetime