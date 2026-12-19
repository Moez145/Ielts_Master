import uuid
from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict


class AttemptAnswerBase(BaseModel):
    submitted_answer: Any | None = None


class AttemptAnswerCreate(AttemptAnswerBase):
    section_attempt_id: uuid.UUID
    question_id: uuid.UUID


class AttemptAnswerUpdate(BaseModel):
    submitted_answer: Any | None = None


class AttemptAnswerResponse(AttemptAnswerBase):
    id: uuid.UUID
    section_attempt_id: uuid.UUID
    question_id: uuid.UUID
    is_correct: bool | None
    marks_awarded: float
    answered_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
