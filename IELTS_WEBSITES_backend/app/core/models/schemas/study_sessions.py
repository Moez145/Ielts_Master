import uuid
from datetime import datetime, timedelta, timezone
from typing import Literal, Self

from pydantic import (
    AwareDatetime,
    BaseModel,
    ConfigDict,
    Field,
    computed_field,
    field_validator,
    model_validator,
)


SessionSkill = Literal[
    "listening",
    "reading",
    "writing",
    "speaking",
    "vocabulary",
    "grammar",
]

MAX_SESSION = timedelta(hours=12)


class StudySessionBase(BaseModel):
    skill: SessionSkill | None = None
    task_id: uuid.UUID | None = None
    notes: str | None = Field(default=None, max_length=2000)

    model_config = ConfigDict(from_attributes=True)

    @field_validator("notes")
    @classmethod
    def validate_notes(cls, value: str | None) -> str | None:
        if value is None:
            return None

        value = value.strip()

        if not value:
            return None

        if len(value) > 2000:
            raise ValueError("Notes cannot exceed 2000 characters")

        return value


# Client-facing: start a timer
class StudySessionStart(StudySessionBase):
    pass


# Client-facing: stop a running timer
class StudySessionStop(BaseModel):
    notes: str | None = Field(default=None, max_length=2000)

    @field_validator("notes")
    @classmethod
    def validate_notes(cls, value: str | None) -> str | None:
        if value is None:
            return None

        value = value.strip()

        if not value:
            return None

        if len(value) > 2000:
            raise ValueError("Notes cannot exceed 2000 characters")

        return value


# Client-facing: manually log a completed session
class StudySessionManualCreate(StudySessionBase):
    started_at: AwareDatetime
    ended_at: AwareDatetime

    @model_validator(mode="after")
    def check_range(self) -> Self:
        if self.ended_at <= self.started_at:
            raise ValueError("ended_at must be after started_at")

        if self.ended_at - self.started_at > MAX_SESSION:
            raise ValueError("A session cannot be longer than 12 hours")

        if self.ended_at > datetime.now(timezone.utc):
            raise ValueError("ended_at cannot be in the future")

        return self


# Standard response
class StudySessionResponse(StudySessionBase):
    id: uuid.UUID
    started_at: AwareDatetime
    ended_at: AwareDatetime | None = None
    duration_seconds: int = Field(ge=0)

    @model_validator(mode="after")
    def validate_duration(self) -> Self:
        if self.ended_at is None:
            if self.duration_seconds != 0:
                raise ValueError(
                    "A running session must have duration_seconds equal to 0"
                )
            return self

        if self.ended_at < self.started_at:
            raise ValueError("ended_at cannot be before started_at")

        calculated_duration = int(
            (self.ended_at - self.started_at).total_seconds()
        )

        if self.duration_seconds != calculated_duration:
            raise ValueError(
                "duration_seconds must match the session timestamps"
            )

        return self

    @computed_field
    @property
    def is_running(self) -> bool:
        return self.ended_at is None


# Aggregates for a time-studied widget
class StudyTimeSummary(BaseModel):
    total_seconds: int = Field(ge=0)
    sessions: int = Field(ge=0)
    by_skill: dict[SessionSkill, int]

    @model_validator(mode="after")
    def validate_summary(self) -> Self:
        if any(seconds < 0 for seconds in self.by_skill.values()):
            raise ValueError("Skill study times cannot be negative")

        if sum(self.by_skill.values()) > self.total_seconds:
            raise ValueError(
                "Skill study times cannot exceed total study time"
            )

        return self
