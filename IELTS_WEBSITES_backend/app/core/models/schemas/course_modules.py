import uuid

from pydantic import BaseModel, ConfigDict, Field


class CourseModuleBase(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    description: str | None = None
    display_order: int = Field(default=0, ge=0)

    model_config = ConfigDict(from_attributes=True)


class CourseModuleCreate(CourseModuleBase):
    # course_id comes from the URL path, not the request body
    pass


class CourseModuleUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = None
    display_order: int | None = Field(default=None, ge=0)


class CourseModuleResponse(CourseModuleBase):
    id: uuid.UUID
    course_id: uuid.UUID