import uuid
from datetime import datetime
from typing import Literal, Self
from Criterion_score import CriterionScoreResponse
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from IELTS_WEBSITES_backend.app.core.models.schemas import Criterion_score

TaskType = Literal["writing", "speaking"]


class EvaluationBase(BaseModel):
    task_type: TaskType
    submitted_text: str | None = Field(default=None, max_length=20000)
    audio_asset_id: uuid.UUID | None = None

    model_config = ConfigDict(from_attributes=True)


# Client-facing: the submission only
class EvaluationCreate(EvaluationBase):
    @model_validator(mode="after")
    def check_input_matches_task(self) -> Self:
        if self.task_type == "writing":
            if not self.submitted_text or not self.submitted_text.strip():
                raise ValueError("submitted_text is required for writing")
            if self.audio_asset_id is not None:
                raise ValueError("audio_asset_id is not allowed for writing")
        else:
            if self.audio_asset_id is None:
                raise ValueError("audio_asset_id is required for speaking")
            if self.submitted_text is not None:
                raise ValueError("submitted_text is not allowed for speaking")
        return self


# Internal only: written by the evaluation service when scoring finishes
class EvaluationResultUpdate(BaseModel):
    transcript: str | None = None
    task_response: str | None = None
    overall_band: float | None = Field(default=None, ge=0, le=9)
    feedback_summary: str | None = None

    @field_validator("overall_band")
    @classmethod
    def check_half_band(cls, v: float | None) -> float | None:
        if v is not None and (v * 2) != int(v * 2):
            raise ValueError("overall_band must be a multiple of 0.5")
        return v


class EvaluationResponse(EvaluationBase):
    id: uuid.UUID
    evaluation_run_id: uuid.UUID
    user_id: uuid.UUID
    transcript: str | None = None
    task_response: str | None = None
    overall_band: float | None = Field(default=None, ge=0, le=9)
    feedback_summary: str | None = None
    created_at: datetime


# Full result view, reusing CriterionScoreResponse from earlier
class EvaluationDetailResponse(EvaluationResponse):
    criteria: list["Criterion_score.CriterionScoreResponse"] = []