import uuid
from datetime import datetime

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
    model_validator,
)


class LessonBase(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    lesson_type: str = Field(min_length=1, max_length=50)
    content: str = Field(min_length=1)
    duration_minutes: int = Field(gt=0)
    display_order: int = Field(default=0, ge=0)

    model_config = ConfigDict(from_attributes=True)

    @field_validator("title", "lesson_type", "content")
    @classmethod
    def strip_non_blank(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Field cannot be blank or whitespace only")

        return value


# Admin/instructor only
class LessonCreate(LessonBase):
    is_published: bool = False


# Admin/instructor only — partial update
class LessonUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    lesson_type: str | None = Field(default=None, min_length=1, max_length=50)
    content: str | None = Field(default=None, min_length=1)
    duration_minutes: int | None = Field(default=None, gt=0)
    display_order: int | None = Field(default=None, ge=0)
    is_published: bool | None = None

    @field_validator("title", "lesson_type", "content")
    @classmethod
    def strip_non_blank(cls, value: str | None) -> str | None:
        if value is None:
            return None

        value = value.strip()

        if not value:
            raise ValueError("Field cannot be blank or whitespace only")

        return value

    @model_validator(mode="after")
    def reject_null_values(self):
        for field_name in self.model_fields_set:
            if getattr(self, field_name) is None:
                raise ValueError(f"{field_name} cannot be null")

        return self


# Learner-facing list view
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


# Admin view
class LessonAdminResponse(LessonResponse):
    created_by: uuid.UUID | None = None
