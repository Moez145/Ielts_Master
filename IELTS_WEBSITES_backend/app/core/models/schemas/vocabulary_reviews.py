import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class VocabularyReviewBase(BaseModel):
    familiarity_level: int = Field(..., ge=0, le=5)


class VocabularyReviewCreate(VocabularyReviewBase):
    user_id: uuid.UUID
    vocabulary_item_id: uuid.UUID
    next_review_at: datetime | None = None
    last_review_at: datetime | None = None


class VocabularyReviewUpdate(BaseModel):
    familiarity_level: int | None = Field(default=None, ge=0, le=5)
    next_review_at: datetime | None = None
    last_review_at: datetime | None = None


class VocabularyReviewResponse(VocabularyReviewBase):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    user_id: uuid.UUID
    vocabulary_item_id: uuid.UUID
    next_review_at: datetime
    last_review_at: datetime | None = None