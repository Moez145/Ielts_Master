import uuid
from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, Field


# Base Schema
class AttemptAnswerBase(BaseModel):
    submitted_answer: Any | None = None


# Create Schema
class AttemptAnswerCreate(AttemptAnswerBase):
    section_attempt_id: uuid.UUID
    question_id: uuid.UUID


# Update Schema
class AttemptAnswerUpdate(BaseModel):
    submitted_answer: Any | None = None


# Response Schema
class AttemptAnswerResponse(AttemptAnswerBase):
    id: uuid.UUID
    section_attempt_id: uuid.UUID
    question_id: uuid.UUID
    is_correct: bool | None
    marks_awarded: float
    answered_at: datetime | None
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)