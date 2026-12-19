import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class AttemptResultBase(BaseModel):
    id: uuid.UUID
    attempt_id: uuid.UUID

    model_config = ConfigDict(from_attributes=True)


class AttemptResultResponse(AttemptResultBase):
    listening_band: float = Field(ge=0, le=9)
    reading_band: float = Field(ge=0, le=9)
    writing_band: float = Field(ge=0, le=9)
    speaking_band: float = Field(ge=0, le=9)
    overall_band: float = Field(ge=0, le=9)
    total_correct_answers: int = Field(ge=0)
    evaluated_at: datetime
