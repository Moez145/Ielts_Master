import uuid
from datetime import date, datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class UserProfileBase(BaseModel):
    first_name: str | None = Field(default=None, max_length=100)
    last_name: str | None = Field(default=None, max_length=100)
    profile_picture_url: str | None = Field(default=None, max_length=255)
    date_of_birth: date | None = None
    country: str | None = Field(default=None, max_length=100)
    native_language: str | None = Field(default=None, max_length=100)
    target_band: float | None = Field(default=None, ge=0.0, le=9.0)
    target_exam_date: date | None = None
    exam_type: Literal["Academic", "General Training"] | str | None = Field(
        default=None,
        max_length=50,
    )


class UserProfileCreate(UserProfileBase):
    user_id: uuid.UUID


class UserProfileUpdate(BaseModel):
    first_name: str | None = Field(default=None, max_length=100)
    last_name: str | None = Field(default=None, max_length=100)
    profile_picture_url: str | None = Field(default=None, max_length=255)
    date_of_birth: date | None = None
    country: str | None = Field(default=None, max_length=100)
    native_language: str | None = Field(default=None, max_length=100)
    target_band: float | None = Field(default=None, ge=0.0, le=9.0)
    target_exam_date: date | None = None
    exam_type: Literal["Academic", "General Training"] | str | None = Field(
        default=None,
        max_length=50,
    )


class UserProfileResponse(UserProfileBase):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    user_id: uuid.UUID
    created_at: datetime
    updated_at: datetime