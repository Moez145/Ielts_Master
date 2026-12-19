import uuid
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

SkillType = Literal["listening", "reading", "writing", "speaking"]
RecommendationPriority = Literal["low", "medium", "high"]


class RecommendationBase(BaseModel):
    skill: SkillType | None = None
    title: str = Field(min_length=1, max_length=150)
    description: str = Field(min_length=1)
    priority: RecommendationPriority = "medium"

    model_config = ConfigDict(from_attributes=True)


# Internal only: written by the evaluator or a scheduled job
class RecommendationCreate(RecommendationBase):
    user_id: uuid.UUID


# Client-facing: the only thing a user can change
class RecommendationUpdate(BaseModel):
    is_completed: bool


class RecommendationResponse(RecommendationBase):
    id: uuid.UUID
    recommendation_date: datetime
    is_completed: bool
    created_at: datetime
