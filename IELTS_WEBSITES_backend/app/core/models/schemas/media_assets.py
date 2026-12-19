import uuid
from datetime import datetime
from typing import Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
    HttpUrl,
)

MediaFileType = Literal["audio", "video", "image", "document"]


class MediaAssetBase(BaseModel):
    file_name: str = Field(min_length=1, max_length=255)
    file_type: MediaFileType
    mime_type: str = Field(min_length=1, max_length=100)
    file_size: int = Field(ge=0)
    duration_seconds: float | None = Field(default=None, ge=0)

    model_config = ConfigDict(from_attributes=True)

    @field_validator("file_name", "mime_type")
    @classmethod
    def strip_non_blank(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Field cannot be blank or whitespace only")

        return value


# Internal only: created by the upload service
class MediaAssetCreate(MediaAssetBase):
    storage_key: str = Field(min_length=1, max_length=500)
    checksum: str = Field(min_length=1, max_length=128)
    uploaded_by: uuid.UUID

    @field_validator("storage_key", "checksum")
    @classmethod
    def strip_internal_fields(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Field cannot be blank or whitespace only")

        return value


# Client-facing response
class MediaAssetResponse(MediaAssetBase):
    id: uuid.UUID
    uploaded_by: uuid.UUID
    created_at: datetime


# Returned after upload with temporary access URL
class MediaAssetWithUrl(MediaAssetResponse):
    url: HttpUrl
    url_expires_at: datetime
