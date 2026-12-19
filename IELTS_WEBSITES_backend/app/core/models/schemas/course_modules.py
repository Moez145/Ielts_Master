import uuid

from pydantic import BaseModel, ConfigDict, Field, field_validator


class CourseModuleBase(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    description: str | None = None
    display_order: int = Field(default=0, ge=0)

    model_config = ConfigDict(from_attributes=True)

    @field_validator("title")
    @classmethod
    def strip_and_validate_title(cls, value: str) -> str:
        stripped = value.strip()
        if not stripped:
            raise ValueError("Title cannot be blank or whitespace only")
        return stripped


class CourseModuleCreate(CourseModuleBase):
    # course_id comes from the URL path, not the request body
    pass


class CourseModuleUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = None
    display_order: int | None = Field(default=None, ge=0)

    @field_validator("title")
    @classmethod
    def strip_and_validate_optional_title(cls, value: str | None) -> str | None:
        if value is None:
            return None
        stripped = value.strip()
        if not stripped:
            raise ValueError("Title cannot be blank or whitespace only")
        return stripped


class CourseModuleResponse(CourseModuleBase):
    id: uuid.UUID
    course_id: uuid.UUID