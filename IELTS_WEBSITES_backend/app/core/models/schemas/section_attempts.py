import uuid
from datetime import datetime
from typing import Literal, Self

from pydantic import BaseModel, ConfigDict, Field, model_validator

SectionAttemptStatus = Literal["in_progress", "submitted", "timed_out"]


class SectionAttemptBase(BaseModel):
    section_id: uuid.UUID

    model_config = ConfigDict(from_attributes=True)


# Client-facing: attempt_id comes from the URL, everything else is server-set
class SectionAttemptCreate(SectionAttemptBase):
    pass


# Internal only: used by the submit route and the timeout job
class SectionAttemptStatusUpdate(BaseModel):
    status: SectionAttemptStatus
    submitted_at: datetime | None = None
    time_spent_seconds: int = Field(ge=0)


class SectionAttemptResponse(SectionAttemptBase):
    id: uuid.UUID
    attempt_id: uuid.UUID
    status: SectionAttemptStatus
    started_at: datetime
    submitted_at: datetime | None = None
    time_spent_seconds: int = Field(ge=0)

    @model_validator(mode="after")
    def check_dates(self) -> Self:
        if self.submitted_at and self.submitted_at < self.started_at:
            raise ValueError("submitted_at cannot be before started_at")
        return self
