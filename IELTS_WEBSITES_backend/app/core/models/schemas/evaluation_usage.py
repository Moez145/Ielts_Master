import uuid
from datetime import datetime

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
)


class EvaluationUsageBase(BaseModel):
    usage_type: str = Field(min_length=1, max_length=100)
    units_used: int = Field(default=1, gt=0)
    evaluation_id: uuid.UUID | None = None

    model_config = ConfigDict(from_attributes=True)

    @field_validator("usage_type")
    @classmethod
    def validate_usage_type(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("usage_type cannot be blank")

        return value


# Internal only: written by the evaluation service after a run
class EvaluationUsageCreate(EvaluationUsageBase):
    user_id: uuid.UUID


class EvaluationUsageResponse(EvaluationUsageBase):
    id: uuid.UUID
    user_id: uuid.UUID
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# For a "how much have I used" endpoint
class EvaluationUsageSummary(BaseModel):
    usage_type: str
    total_units: int = Field(ge=0)
    period_start: datetime
    period_end: datetime
