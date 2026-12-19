import uuid
from datetime import datetime
from typing import Literal, Self

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
    model_validator,
)


RunStatus = Literal["pending", "processing", "completed", "failed"]


class EvaluationRunBase(BaseModel):
    evaluation_type: str = Field(min_length=1, max_length=50)
    attempt_id: uuid.UUID | None = None

    model_config = ConfigDict(from_attributes=True)

    @field_validator("evaluation_type")
    @classmethod
    def validate_evaluation_type(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("evaluation_type cannot be blank")

        return value


class EvaluationRunCreate(EvaluationRunBase):
    pass


class EvaluationRunUpdate(BaseModel):
    status: RunStatus | None = None
    input_tokens: int | None = Field(default=None, ge=0)
    output_tokens: int | None = Field(default=None, ge=0)
    processing_time_ms: int | None = Field(default=None, ge=0)
    error_message: str | None = None
    completed_at: datetime | None = None
    model_id: uuid.UUID | None = None


class EvaluationRunResponse(EvaluationRunBase):
    id: uuid.UUID
    user_id: uuid.UUID
    model_id: uuid.UUID | None
    status: RunStatus
    input_tokens: int = Field(ge=0)
    output_tokens: int = Field(ge=0)
    processing_time_ms: int | None = Field(default=None, ge=0)
    error_message: str | None = None
    started_at: datetime
    completed_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)

    @model_validator(mode="after")
    def check_completion_order(self) -> Self:
        if (
            self.completed_at is not None
            and self.completed_at < self.started_at
        ):
            raise ValueError(
                "completed_at cannot be before started_at"
            )

        return self
