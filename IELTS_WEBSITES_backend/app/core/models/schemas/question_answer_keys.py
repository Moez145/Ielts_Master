import uuid
from datetime import datetime
from typing import Any

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    JsonValue,
    field_validator,
)


class AnswerKeyBase(BaseModel):
    correct_answer: JsonValue
    acceptable_answers: JsonValue | None = None
    marking_rule: dict[str, Any] | None = None
    case_sensitive: bool = False
    explanation: str | None = None

    model_config = ConfigDict(from_attributes=True)

    @field_validator("correct_answer")
    @classmethod
    def reject_empty_answer(cls, v: JsonValue) -> JsonValue:
        if v is None or v == "" or v == [] or v == {}:
            raise ValueError("correct_answer cannot be empty")
        return v


# Admin only: question_id comes from the URL, version is assigned by the server
class AnswerKeyCreate(AnswerKeyBase):
    pass


# Admin only: explanation is the only field safe to edit in place
class AnswerKeyExplanationUpdate(BaseModel):
    explanation: str | None = None


# Admin only: full view
class AnswerKeyAdminResponse(AnswerKeyBase):
    id: uuid.UUID
    question_id: uuid.UUID
    version: int = Field(ge=1)
    is_active: bool
    created_at: datetime
    updated_at: datetime


# Learner-facing, ONLY after the attempt is submitted: no marking_rule
class AnswerKeyReview(BaseModel):
    question_id: uuid.UUID
    correct_answer: JsonValue
    acceptable_answers: JsonValue | None = None
    explanation: str | None = None

    model_config = ConfigDict(from_attributes=True)


# Internal only: used by the grader, never a response_model
class AnswerKeyForGrading(AnswerKeyBase):
    id: uuid.UUID
    question_id: uuid.UUID
    version: int
