import uuid
from datetime import datetime
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field

SkillType = Literal["listening", "reading", "writing", "speaking"]
Band = Annotated[float, Field(ge=0, le=9, multiple_of=0.5)]


class SkillProgressBase(BaseModel):
    skill: SkillType
    current_band: Band = 0.0
    target_band: Band = 5.0
    total_practice_sessions: int = Field(default=0, ge=0)

    model_config = ConfigDict(from_attributes=True)


# Internal only: written by scoring services after an attempt or evaluation
class SkillProgressSystemUpdate(BaseModel):
    current_band: Band | None = None
    sessions_increment: int = Field(default=0, ge=0)


# Client-facing: the only user-editable field
class SkillProgressTargetUpdate(BaseModel):
    target_band: Band


class SkillProgressResponse(SkillProgressBase):
    id: uuid.UUID
    updated_at: datetime
    gap_to_target: float  # computed, see below


# Summary for a dashboard: all four skills at once
class SkillProgressSummary(BaseModel):
    skills: list[SkillProgressResponse]
    average_current: float
    average_target: float
