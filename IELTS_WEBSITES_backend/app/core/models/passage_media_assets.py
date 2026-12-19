import uuid
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, HttpUrl


MediaPurpose = Literal["audio", "image", "diagram", "transcript"]


class PassageMediaAssetBase(BaseModel):
    purpose: MediaPurpose
    display_order: int = Field(default=0, ge=0)

    model_config = ConfigDict(from_attributes=True)


class PassageMediaAssetCreate(PassageMediaAssetBase):
    media_asset_id: uuid.UUID


class PassageMediaAssetUpdate(BaseModel):
    purpose: MediaPurpose | None = None
    display_order: int | None = Field(default=None, ge=0)


class PassageMediaAssetResponse(PassageMediaAssetBase):
    passage_id: uuid.UUID
    media_asset_id: uuid.UUID


class PassageMediaAssetDetail(PassageMediaAssetBase):
    media_asset_id: uuid.UUID
    file_name: str
    mime_type: str
    duration_seconds: float | None = None
    url: HttpUrl
    url_expires_at: datetime
