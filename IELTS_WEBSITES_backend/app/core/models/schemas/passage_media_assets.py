import uuid
from datetime import datetime
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field

# Adjust to the purposes you actually use
MediaPurpose = Literal["audio", "image", "diagram", "transcript"]


class PassageMediaAssetBase(BaseModel):
    purpose: str = Field(min_length=1, max_length=50)
    display_order: int = Field(default=0, ge=0)

    model_config = ConfigDict(from_attributes=True)


# Admin only: passage_id comes from the URL
class PassageMediaAssetCreate(PassageMediaAssetBase):
    media_asset_id: uuid.UUID


# Admin only: the link is identified by (passage_id, media_asset_id) in the URL
class PassageMediaAssetUpdate(BaseModel):
    purpose: str | None = Field(default=None, min_length=1, max_length=50)
    display_order: int | None = Field(default=None, ge=0)


class PassageMediaAssetResponse(PassageMediaAssetBase):
    passage_id: uuid.UUID
    media_asset_id: uuid.UUID


# Learner-facing: the link plus the asset metadata and a temporary URL
class PassageMediaAssetDetail(PassageMediaAssetBase):
    media_asset_id: uuid.UUID
    file_name: str
    mime_type: str
    duration_seconds: float | None = None
    url: str
    url_expires_at: datetime