import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class LessonBase(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    lesson_type: str = Field(min_length=1, max_length=50)
    content: str = Field(min_length=1)
    duration_minutes: int = Field(gt=0)
    display_order: int = Field(default=0, ge=0)

    model_config = ConfigDict(from_attributes=True)


# Admin/instructor only. module_id comes from the URL, created_by from the token
class LessonCreate(LessonBase):
    is_published: bool = False


# Admin/instructor only
class LessonUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    lesson_type: str | None = Field(default=None, min_length=1, max_length=50)
    content: str | None = Field(default=None, min_length=1)
    duration_minutes: int | None = Field(default=None, gt=0)
    display_order: int | None = Field(default=None, ge=0)
    is_published: bool | None = None


# Learner-facing list view: no heavy `content` field
class LessonListItem(BaseModel):
    id: uuid.UUID
    module_id: uuid.UUID
    title: str
    lesson_type: str
    duration_minutes: int
    display_order: int

    model_config = ConfigDict(from_attributes=True)


# Learner-facing detail view
class LessonResponse(LessonBase):
    id: uuid.UUID
    module_id: uuid.UUID
    is_published: bool
    created_at: datetime


# Admin view: also shows the author
class LessonAdminResponse(LessonResponse):
    created_by: uuid.UUID | None = None