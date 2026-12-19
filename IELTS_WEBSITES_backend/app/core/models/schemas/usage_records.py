import uuid
from typing import Self

from pydantic import (
    AwareDatetime,
    BaseModel,
    ConfigDict,
    Field,
    computed_field,
    field_validator,
    model_validator,
)


class UsageRecordBase(BaseModel):
    feature_key: str = Field(min_length=1, max_length=100)
    usage_count: int = Field(default=0, ge=0)
    period_start: AwareDatetime
    period_end: AwareDatetime

    model_config = ConfigDict(from_attributes=True)

    @field_validator("feature_key")
    @classmethod
    def clean_feature_key(cls, v: str) -> str:
        v = v.strip()

        if not v:
            raise ValueError("feature_key cannot be blank")

        return v

    @model_validator(mode="after")
    def check_period(self) -> Self:
        if self.period_end <= self.period_start:
            raise ValueError("period_end must be after period_start")

        return self


# Internal only: created by quota service
class UsageRecordCreate(UsageRecordBase):
    user_id: uuid.UUID
    plan_id: uuid.UUID


# Admin/support view
class UsageRecordResponse(UsageRecordBase):
    id: uuid.UUID
    user_id: uuid.UUID
    plan_id: uuid.UUID
    created_at: AwareDatetime


# Client-facing quota status
class FeatureUsageStatus(BaseModel):
    feature_key: str = Field(min_length=1, max_length=100)
    feature_name: str = Field(min_length=1, max_length=255)
    used: int = Field(ge=0)
    limit: int | None = Field(default=None, ge=0)
    period_start: AwareDatetime
    resets_at: AwareDatetime

    @field_validator("feature_key", "feature_name")
    @classmethod
    def clean_text(cls, v: str) -> str:
        v = v.strip()

        if not v:
            raise ValueError("Value cannot be blank")

        return v

    @model_validator(mode="after")
    def check_period(self) -> Self:
        if self.resets_at <= self.period_start:
            raise ValueError("resets_at must be after period_start")

        if self.limit is not None and self.used > self.limit:
            raise ValueError("used cannot exceed limit")

        return self

    @computed_field
    @property
    def unlimited(self) -> bool:
        return self.limit is None

    @computed_field
    @property
    def remaining(self) -> int | None:
        return None if self.limit is None else max(0, self.limit - self.used)
