import uuid
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

CourseDifficulty = Literal["beginner", "intermediate", "advanced"]


def _strip_required(value: str, field_name: str) -> str:
    cleaned = value.strip()
    if not cleaned:
        raise ValueError(f"{field_name} cannot be blank")
    return cleaned


def _strip_optional(value: str | None, field_name: str) -> str | None:
    if value is None:
        return None
    return _strip_required(value, field_name)


class CourseBase(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    description: str = Field(min_length=1)
    category: str = Field(min_length=1, max_length=100)
    difficulty: CourseDifficulty
    thumbnail_url: str | None = Field(default=None, max_length=500)

    model_config = ConfigDict(from_attributes=True)

    @field_validator("title", "description", "category")
    @classmethod
    def validate_non_blank_strings(cls, value: str, info) -> str:
        return _strip_required(value, info.field_name.capitalize())

    @field_validator("thumbnail_url")
    @classmethod
    def validate_thumbnail_url(cls, value: str | None) -> str | None:
        if value is None:
            return None
        cleaned = value.strip()
        if not cleaned:
            return None
        if not (cleaned.startswith("https://") or cleaned.startswith("http://") or cleaned.startswith("/")):
            raise ValueError("thumbnail_url must start with http://, https://, or /")
        return cleaned


class CourseCreate(CourseBase):
    is_published: bool = False


class CourseUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = Field(default=None, min_length=1)
    category: str | None = Field(default=None, min_length=1, max_length=100)
    difficulty: CourseDifficulty | None = None
    thumbnail_url: str | None = Field(default=None, max_length=500)
    is_published: bool | None = None

    @field_validator("title", "description", "category")
    @classmethod
    def validate_optional_strings(cls, value: str | None, info) -> str | None:
        return _strip_optional(value, info.field_name.capitalize())

    @field_validator("thumbnail_url")
    @classmethod
    def validate_optional_thumbnail_url(cls, value: str | None) -> str | None:
        if value is None:
            return None
        cleaned = value.strip()
        if not cleaned:
            return None
        if not (cleaned.startswith("https://") or cleaned.startswith("http://") or cleaned.startswith("/")):
            raise ValueError("thumbnail_url must start with http://, https://, or /")
        return cleaned


class CourseResponse(CourseBase):
    id: uuid.UUID
    is_published: bool
    created_at: datetime