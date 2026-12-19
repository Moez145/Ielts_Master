import uuid
from datetime import datetime
from typing import Literal, Self

from pydantic import BaseModel, ConfigDict, Field, model_validator

from app.core.models.schemas.attempt_results import AttemptResultResponse

AttemptStatus = Literal[
    "in_progress",
    "submitted",
    "completed",
    "abandoned",
    "timed_out",
]


class PracticeAttemptBase(BaseModel):
    test_id: uuid.UUID

    model_config = ConfigDict(from_attributes=True)


# Client-facing: user_id comes from authentication
class PracticeAttemptCreate(PracticeAttemptBase):
    pass


# Internal only
class PracticeAttemptStatusUpdate(BaseModel):
    status: AttemptStatus
    submitted_at: datetime | None = None
    completed_at: datetime | None = None

    @model_validator(mode="after")
    def check_timestamp_order(self) -> Self:
        if (
            self.submitted_at is not None
            and self.completed_at is not None
            and self.completed_at < self.submitted_at
        ):
            raise ValueError(
                "completed_at cannot be before submitted_at"
            )

        return self


class PracticeAttemptResponse(PracticeAttemptBase):
    id: uuid.UUID
    user_id: uuid.UUID
    attempt_number: int = Field(ge=1)
    status: AttemptStatus
    started_at: datetime
    submitted_at: datetime | None = None
    completed_at: datetime | None = None
    created_at: datetime

    @model_validator(mode="after")
    def check_timestamps(self) -> Self:
        if (
            self.submitted_at is not None
            and self.submitted_at < self.started_at
        ):
            raise ValueError("submitted_at cannot be before started_at")

        if (
            self.completed_at is not None
            and self.completed_at < self.started_at
        ):
            raise ValueError("completed_at cannot be before started_at")

        if (
            self.submitted_at is not None
            and self.completed_at is not None
            and self.completed_at < self.submitted_at
        ):
            raise ValueError("completed_at cannot be before submitted_at")

        return self


# Result view
class PracticeAttemptWithResult(PracticeAttemptResponse):
    result: AttemptResultResponse | None = Field(default=None)
