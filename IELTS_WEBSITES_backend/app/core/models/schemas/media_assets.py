import uuid
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

MediaFileType = Literal["audio", "video", "image", "document"]


class MediaAssetBase(BaseModel):
    file_name: str = Field(min_length=1, max_length=255)
    file_type: str = Field(min_length=1, max_length=50)
    mime_type: str = Field(min_length=1, max_length=100)
    file_size: int = Field(ge=0)
    duration_seconds: float | None = Field(default=None, ge=0)

    model_config = ConfigDict(from_attributes=True)


# Internal only: built by the upload service after the file is validated and stored
class MediaAssetCreate(MediaAssetBase):
    storage_key: str = Field(min_length=1, max_length=500)
    checksum: str = Field(min_length=1, max_length=128)
    uploaded_by: uuid.UUID


# Client-facing: no storage_key, no checksum
class MediaAssetResponse(MediaAssetBase):
    id: uuid.UUID
    uploaded_by: uuid.UUID
    created_at: datetime


# Returned after an upload, with a temporary URL to play or download
class MediaAssetWithUrl(MediaAssetResponse):
    url: str
    url_expires_at: datetime