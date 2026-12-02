import uuid
from datetime import date, datetime, timedelta
from typing import Annotated, Literal, Self

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    computed_field,
    model_validator,
)

from IELTS_WEBSITES_backend.app.core.models.schemas.study_plan_tasks import StudyPlanTaskResponse

PlanStatus = Literal["active", "completed", "paused", "cancelled"]
UserPlanStatus = Literal["active", "paused", "cancelled"]  # "completed" is set by the server
Band = Annotated[float, Field(ge=0, le=9, multiple_of=0.5)]

MAX_PLAN_SPAN = timedelta(days=365)


class StudyPlanBase(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=2000)
    start_date: date
    end_date: date
    target_band: Band

    model_config = ConfigDict(from_attributes=True)

    @model_validator(mode="after")
    def check_dates(self) -> Self:
        if self.end_date < self.start_date:
            raise ValueError("end_date cannot be before start_date")
        if self.end_date - self.start_date > MAX_PLAN_SPAN:
            raise ValueError("a plan cannot span more than 1 year")
        return self


# Client-facing: user_id comes from the token, status starts "active"
class StudyPlanCreate(StudyPlanBase):
    pass


# Client-facing PATCH: all-optional, so the date check runs in the route on the merged row
class StudyPlanUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=2000)
    end_date: date | None = None
    target_band: Band | None = None
    status: UserPlanStatus | None = None


class StudyPlanResponse(StudyPlanBase):
    id: uuid.UUID
    status: PlanStatus
    created_at: datetime

    @computed_field
    @property
    def days_remaining(self) -> int:
        return max(0, (self.end_date - date.today()).days)


# Plan with progress computed from its tasks (built in the route)
class StudyPlanWithProgress(StudyPlanResponse):
    total_tasks: int = Field(ge=0)
    completed_tasks: int = Field(ge=0)
    skipped_tasks: int = Field(ge=0)
    progress_percentage: float = Field(ge=0, le=100)


# Full detail, reusing StudyPlanTaskResponse from earlier
class StudyPlanDetail(StudyPlanWithProgress):
    tasks: list["StudyPlanTaskResponse"] = []