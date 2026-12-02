import uuid
from datetime import datetime, timedelta, timezone
from typing import Literal, Self

from pydantic import (
    AwareDatetime,
    BaseModel,
    ConfigDict,
    Field,
    computed_field,
    model_validator,
)

# Includes vocabulary and grammar, to match StudyPlanTask
SessionSkill = Literal["listening", "reading", "writing", "speaking", "vocabulary", "grammar"]

MAX_SESSION = timedelta(hours=12)


class StudySessionBase(BaseModel):
    skill: SessionSkill | None = None
    task_id: uuid.UUID | None = None
    notes: str | None = Field(default=None, max_length=2000)

    model_config = ConfigDict(from_attributes=True)


# Client-facing: start a timer. user_id from the token, started_at set by the server.
class StudySessionStart(StudySessionBase):
    pass


# Client-facing: stop the timer. The server computes ended_at and duration_seconds.
class StudySessionStop(BaseModel):
    notes: str | None = Field(default=None, max_length=2000)


# Client-facing: log a session after the fact ("I studied for 40 minutes yesterday")
class StudySessionManualCreate(StudySessionBase):
    started_at: AwareDatetime
    ended_at: AwareDatetime

    @model_validator(mode="after")
    def check_range(self) -> Self:
        if self.ended_at <= self.started_at:
            raise ValueError("ended_at must be after started_at")
        if self.ended_at - self.started_at > MAX_SESSION:
            raise ValueError("a session cannot be longer than 12 hours")
        if self.ended_at > datetime.now(timezone.utc):
            raise ValueError("ended_at cannot be in the future")
        return self


class StudySessionResponse(StudySessionBase):
    id: uuid.UUID
    started_at: datetime
    ended_at: datetime | None = None
    duration_seconds: int = Field(ge=0)

    @computed_field
    @property
    def is_running(self) -> bool:
        return self.ended_at is None


# Aggregates for a "time studied" widget
class StudyTimeSummary(BaseModel):
    total_seconds: int
    sessions: int
    by_skill: dict[str, int]