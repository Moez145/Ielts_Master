import uuid
from datetime import date, datetime, timedelta
from typing import Annotated, Literal, Self

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    computed_field,
    field_validator,
    model_validator,
)

from app.core.models.schemas.study_plan_tasks import StudyPlanTaskResponse


PlanStatus = Literal["active", "completed", "paused", "cancelled"]
UserPlanStatus = Literal["active", "paused", "cancelled"]

Band = Annotated[float, Field(ge=0, le=9, multiple_of=0.5)]

MAX_PLAN_SPAN = timedelta(days=365)


class StudyPlanBase(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=2000)
    start_date: date
    end_date: date
    target_band: Band

    model_config = ConfigDict(from_attributes=True)

    @field_validator("title")
    @classmethod
    def validate_title(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Title cannot be blank")

        return value

    @field_validator("description")
    @classmethod
    def validate_description(cls, value: str | None) -> str | None:
        if value is None:
            return None

        value = value.strip()

        if not value:
            return None

        if len(value) > 2000:
            raise ValueError("Description cannot exceed 2000 characters")

        return value

    @model_validator(mode="after")
    def check_dates(self) -> Self:
        if self.end_date < self.start_date:
            raise ValueError("end_date cannot be before start_date")

        if self.end_date - self.start_date > MAX_PLAN_SPAN:
            raise ValueError("A study plan cannot span more than one year")

        return self


# Client-facing creation
class StudyPlanCreate(StudyPlanBase):
    pass


# Client-facing PATCH
class StudyPlanUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=2000)
    start_date: date | None = None
    end_date: date | None = None
    target_band: Band | None = None
    status: UserPlanStatus | None = None

    @field_validator("title")
    @classmethod
    def validate_title(cls, value: str | None) -> str | None:
        if value is None:
            return None

        value = value.strip()

        if not value:
            raise ValueError("Title cannot be blank")

        return value

    @field_validator("description")
    @classmethod
    def validate_description(cls, value: str | None) -> str | None:
        if value is None:
            return None

        value = value.strip()

        return value or None


# Standard response
class StudyPlanResponse(StudyPlanBase):
    id: uuid.UUID
    status: PlanStatus
    created_at: datetime

    @computed_field
    @property
    def days_remaining(self) -> int:
        return max(0, (self.end_date - date.today()).days)


# Plan with calculated progress
class StudyPlanWithProgress(StudyPlanResponse):
    total_tasks: int = Field(ge=0)
    completed_tasks: int = Field(ge=0)
    skipped_tasks: int = Field(ge=0)
    progress_percentage: float = Field(ge=0, le=100)

    @model_validator(mode="after")
    def validate_task_counts(self) -> Self:
        if self.completed_tasks + self.skipped_tasks > self.total_tasks:
            raise ValueError(
                "Completed and skipped tasks cannot exceed total tasks"
            )

        return self


# Full plan detail
class StudyPlanDetail(StudyPlanWithProgress):
    tasks: list[StudyPlanTaskResponse] = Field(default_factory=list)
