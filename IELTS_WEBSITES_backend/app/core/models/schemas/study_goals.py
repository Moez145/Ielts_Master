import uuid
from datetime import date, datetime, timedelta
from typing import Literal, Self

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    computed_field,
    model_validator,
)

GoalStatus = Literal["active", "completed", "paused", "cancelled"]
UserGoalStatus = Literal["active", "paused", "cancelled"]  # "completed" is set by the server

MAX_GOAL_SPAN = timedelta(days=730)


class StudyGoalBase(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=2000)
    target_value: float = Field(gt=0, le=1_000_000)
    start_date: date
    target_date: date

    model_config = ConfigDict(from_attributes=True)

    @model_validator(mode="after")
    def check_dates(self) -> Self:
        if self.target_date < self.start_date:
            raise ValueError("target_date cannot be before start_date")
        if self.target_date - self.start_date > MAX_GOAL_SPAN:
            raise ValueError("a goal cannot span more than 2 years")
        return self


# Client-facing: user_id from the token; status starts "active", current_value starts at 0
class StudyGoalCreate(StudyGoalBase):
    pass


# Client-facing PATCH: all-optional, so the date check runs in the route on the merged row
class StudyGoalUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=2000)
    target_value: float | None = Field(default=None, gt=0, le=1_000_000)
    target_date: date | None = None
    status: UserGoalStatus | None = None


# Client-facing: log progress
class StudyGoalProgressUpdate(BaseModel):
    current_value: float = Field(ge=0, le=1_000_000)


class StudyGoalResponse(StudyGoalBase):
    id: uuid.UUID
    current_value: float = Field(ge=0)
    status: GoalStatus
    created_at: datetime

    @computed_field
    @property
    def progress_percentage(self) -> float:
        return round(min(100.0, self.current_value / self.target_value * 100), 1)

    @computed_field
    @property
    def days_remaining(self) -> int:
        return max(0, (self.target_date - date.today()).days)
