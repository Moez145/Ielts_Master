from datetime import datetime
from typing import Any
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class AnswerEventCreate(BaseModel):
    attempt_answer_id: UUID
    previous_answer: dict[str, Any] | None = None
    new_answer: dict[str, Any] | None = None
    event_type: str = Field(min_length=1, max_length=30)


class AnswerEventUpdate(BaseModel):
    previous_answer: dict[str, Any] | None = None
    new_answer: dict[str, Any] | None = None
    event_type: str | None = Field(
        default=None,
        min_length=1,
        max_length=30
    )


class AnswerEventResponse(BaseModel):
    id: UUID
    attempt_answer_id: UUID
    previous_answer: dict[str, Any] | None
    new_answer: dict[str, Any] | None
    event_type: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
