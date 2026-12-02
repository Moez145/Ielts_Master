import uuid
from datetime import datetime
from typing import Literal, Self

from pydantic import BaseModel, ConfigDict, Field, model_validator

from IELTS_WEBSITES_backend.app.core.models.schemas.attempt_results import AttemptResultResponse

AttemptStatus = Literal["in_progress", "submitted", "completed", "abandoned", "timed_out"]


class PracticeAttemptBase(BaseModel):
    test_id: uuid.UUID

    model_config = ConfigDict(from_attributes=True)


# Client-facing: user_id comes from the token; attempt_number, status and timestamps are server-set
class PracticeAttemptCreate(PracticeAttemptBase):
    pass


# Internal only: used by services (submit, scoring finished, timeout job)
class PracticeAttemptStatusUpdate(BaseModel):
    status: AttemptStatus
    submitted_at: datetime | None = None
    completed_at: datetime | None = None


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
        if self.submitted_at and self.submitted_at < self.started_at:
            raise ValueError("submitted_at cannot be before started_at")
        if self.completed_at and self.completed_at < self.started_at:
            raise ValueError("completed_at cannot be before started_at")
        return self


# Result view, reusing AttemptResultResponse from the first schema you shared
class PracticeAttemptWithResult(PracticeAttemptResponse):
    result: "AttemptResultResponse | None" = None