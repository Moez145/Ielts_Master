import uuid
from datetime import datetime, timezone
from typing import Annotated, Literal, Self

from pydantic import (
    AwareDatetime,
    BaseModel,
    ConfigDict,
    Field,
    model_validator,
)

ScoreSkill = Literal["listening", "reading", "writing", "speaking", "overall"]
ScoreSource = Literal["practice_test", "mock_test", "ai_evaluation", "manual"]
Band = Annotated[float, Field(ge=0, le=9, multiple_of=0.5)]


class ScoreHistoryBase(BaseModel):
    skill: ScoreSkill
    band_score: Band

    model_config = ConfigDict(from_attributes=True)


# Internal only: written by the scoring services after an attempt or evaluation
class ScoreHistoryCreate(ScoreHistoryBase):
    user_id: uuid.UUID
    source_type: Literal["practice_test", "mock_test", "ai_evaluation"]
    source_id: uuid.UUID  # required for system sources
    recorded_at: AwareDatetime | None = None


# Client-facing: a self-reported score. user_id comes from the token,
# source_type is forced to "manual", and source_id is always empty.
class ScoreHistoryManualCreate(ScoreHistoryBase):
    recorded_at: AwareDatetime | None = None

    @model_validator(mode="after")
    def check_not_future(self) -> Self:
        if self.recorded_at and self.recorded_at > datetime.now(timezone.utc):
            raise ValueError("recorded_at cannot be in the future")
        return self


class ScoreHistoryResponse(ScoreHistoryBase):
    id: uuid.UUID
    source_type: ScoreSource
    source_id: uuid.UUID | None = None
    recorded_at: datetime

    @model_validator(mode="after")
    def check_source_consistency(self) -> Self:
        if (self.source_type == "manual") != (self.source_id is None):
            raise ValueError("source_id must be empty for manual entries and set otherwise")
        return self


# Lightweight point for charts
class ScoreHistoryPoint(BaseModel):
    skill: ScoreSkill
    band_score: float
    recorded_at: datetime

    model_config = ConfigDict(from_attributes=True)
