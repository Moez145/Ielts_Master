import uuid
from datetime import datetime
from typing import Self

from pydantic import (
    AwareDatetime,
    BaseModel,
    ConfigDict,
    Field,
    computed_field,
    model_validator,
)


class UsageRecordBase(BaseModel):
    feature_key: str = Field(min_length=1, max_length=100)
    usage_count: int = Field(default=0, ge=0)
    period_start: AwareDatetime
    period_end: AwareDatetime

    model_config = ConfigDict(from_attributes=True)

    @model_validator(mode="after")
    def check_period(self) -> Self:
        if self.period_end <= self.period_start:
            raise ValueError("period_end must be after period_start")
        return self


# Internal only: created by the quota service on first use in a period
class UsageRecordCreate(UsageRecordBase):
    user_id: uuid.UUID
    plan_id: uuid.UUID


# Admin/support view of the raw row
class UsageRecordResponse(UsageRecordBase):
    id: uuid.UUID
    plan_id: uuid.UUID
    created_at: datetime


# Client-facing: usage against the plan's limit, built in the route
class FeatureUsageStatus(BaseModel):
    feature_key: str
    feature_name: str
    used: int = Field(ge=0)
    limit: int | None = None  # None = unlimited
    period_start: datetime
    resets_at: datetime

    @computed_field
    @property
    def unlimited(self) -> bool:
        return self.limit is None

    @computed_field
    @property
    def remaining(self) -> int | None:
        return None if self.limit is None else max(0, self.limit - self.used)