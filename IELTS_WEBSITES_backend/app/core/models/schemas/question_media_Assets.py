import uuid
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

# Adjust to the purposes you actually use
QuestionMediaPurpose = Literal["image", "audio", "diagram", "map"]


class QuestionMediaAssetBase(BaseModel):
    purpose: QuestionMediaPurpose
    display_order: int = Field(default=0, ge=0)

    model_config = ConfigDict(from_attributes=True)


# Admin only: question_id comes from the URL
class QuestionMediaAssetCreate(QuestionMediaAssetBase):
    media_asset_id: uuid.UUID


# Admin only: the link is identified by (question_id, media_asset_id) in the URL
class QuestionMediaAssetUpdate(BaseModel):
    purpose: QuestionMediaPurpose | None = None
    display_order: int | None = Field(default=None, ge=0)


class QuestionMediaAssetResponse(QuestionMediaAssetBase):
    question_id: uuid.UUID
    media_asset_id: uuid.UUID


# Learner-facing: the link plus asset metadata and a short-lived signed URL
class QuestionMediaAssetDetail(QuestionMediaAssetBase):
    media_asset_id: uuid.UUID
    file_name: str
    mime_type: str
    duration_seconds: float | None = None
    url: str
    url_expires_at: datetime
