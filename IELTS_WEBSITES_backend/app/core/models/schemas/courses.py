import uuid
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

CourseDifficulty = Literal["beginner", "intermediate", "advanced"]


class CourseBase(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    description: str = Field(min_length=1)
    category: str = Field(min_length=1, max_length=100)
    difficulty: CourseDifficulty
    thumbnail_url: str | None = Field(default=None, max_length=500)

    model_config = ConfigDict(from_attributes=True)


class CourseCreate(CourseBase):
    is_published: bool = False


class CourseUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = Field(default=None, min_length=1)
    category: str | None = Field(default=None, min_length=1, max_length=100)
    difficulty: CourseDifficulty | None = None
    thumbnail_url: str | None = Field(default=None, max_length=500)
    is_published: bool | None = None


class CourseResponse(CourseBase):
    id: uuid.UUID
    is_published: bool
    created_at: datetime