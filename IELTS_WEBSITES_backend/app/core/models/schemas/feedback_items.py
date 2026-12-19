import uuid
from datetime import datetime
from typing import Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
)

FeedbackSeverity = Literal["low", "medium", "high"]


class FeedbackItemBase(BaseModel):
    category: str = Field(min_length=1, max_length=100)
    original_text: str = Field(min_length=1)
    suggested_text: str = Field(min_length=1)
    explanation: str = Field(min_length=1)
    severity: FeedbackSeverity

    model_config = ConfigDict(from_attributes=True)

    @field_validator(
        "category",
        "original_text",
        "suggested_text",
        "explanation",
    )
    @classmethod
    def strip_non_blank(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Field cannot be blank or whitespace only")

        return value


# Internal only: written by the evaluation service
class FeedbackItemCreate(FeedbackItemBase):
    evaluation_id: uuid.UUID


class FeedbackItemResponse(FeedbackItemBase):
    id: uuid.UUID
    evaluation_id: uuid.UUID
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
