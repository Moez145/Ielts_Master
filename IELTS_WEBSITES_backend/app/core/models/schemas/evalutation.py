import uuid
from datetime import datetime
from typing import Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
    model_validator,
)

from app.core.models.schemas.Criterion_score import CriterionScoreResponse


TaskType = Literal["writing", "speaking"]


class EvaluationBase(BaseModel):
    task_type: TaskType
    submitted_text: str | None = Field(
        default=None,
        max_length=20000
    )
    audio_asset_id: uuid.UUID | None = None

    model_config = ConfigDict(from_attributes=True)


class EvaluationCreate(EvaluationBase):

    @model_validator(mode="after")
    def check_input_matches_task(self):
        if self.task_type == "writing":
            if (
                self.submitted_text is None
                or not self.submitted_text.strip()
            ):
                raise ValueError(
                    "submitted_text is required for writing"
                )

            if self.audio_asset_id is not None:
                raise ValueError(
                    "audio_asset_id is not allowed for writing"
                )

        elif self.task_type == "speaking":
            if self.audio_asset_id is None:
                raise ValueError(
                    "audio_asset_id is required for speaking"
                )

        return self


class EvaluationResultUpdate(BaseModel):
    transcript: str | None = None
    task_response: str | None = None
    overall_band: float | None = Field(
        default=None,
        ge=0,
        le=9
    )
    feedback_summary: str | None = None

    @field_validator("overall_band")
    @classmethod
    def check_half_band(cls, value: float | None):
        if value is not None and (value * 2) != int(value * 2):
            raise ValueError(
                "overall_band must be a multiple of 0.5"
            )
        return value


class EvaluationResponse(EvaluationBase):
    id: uuid.UUID
    evaluation_run_id: uuid.UUID
    user_id: uuid.UUID
    transcript: str | None = None
    task_response: str | None = None
    overall_band: float | None = None
    feedback_summary: str | None = None
    created_at: datetime


class EvaluationDetailResponse(EvaluationResponse):
    criteria: list[CriterionScoreResponse] = Field(
        default_factory=list
    )
