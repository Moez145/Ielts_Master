import uuid
from typing import Literal, Self

from pydantic import (
    AwareDatetime,
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
    model_validator,
)

from app.core.models.schemas.passages import PassageResponse
from app.core.models.schemas.question_group import QuestionGroupWithQuestions


SectionType = Literal["listening", "reading", "writing", "speaking"]


class TestSectionBase(BaseModel):
    title: str | None = Field(default=None, max_length=255)
    instruction: str | None = Field(default=None, max_length=5000)
    duration_minutes: int | None = Field(default=None, gt=0, le=300)
    total_marks: int | None = Field(default=None, gt=0)
    display_order: int = Field(ge=0)

    model_config = ConfigDict(from_attributes=True)

    @field_validator("title", "instruction")
    @classmethod
    def clean_text(cls, v: str | None) -> str | None:
        if v is None:
            return None

        v = v.strip()
        return v or None


# Admin only
class TestSectionCreate(TestSectionBase):
    section_type: SectionType


# Admin only: PATCH
class TestSectionUpdate(BaseModel):
    title: str | None = Field(default=None, max_length=255)
    instruction: str | None = Field(default=None, max_length=5000)
    duration_minutes: int | None = Field(default=None, gt=0, le=300)
    total_marks: int | None = Field(default=None, gt=0)
    display_order: int | None = Field(default=None, ge=0)

    @field_validator("title", "instruction")
    @classmethod
    def clean_text(cls, v: str | None) -> str | None:
        if v is None:
            return None

        v = v.strip()
        return v or None

    @model_validator(mode="after")
    def validate_update(self) -> Self:
        if not self.model_fields_set:
            raise ValueError("At least one field must be provided")

        return self


# Admin bulk reorder
class TestSectionReorder(BaseModel):
    section_ids: list[uuid.UUID] = Field(min_length=1, max_length=20)

    @field_validator("section_ids")
    @classmethod
    def unique_section_ids(cls, v: list[uuid.UUID]) -> list[uuid.UUID]:
        if len(v) != len(set(v)):
            raise ValueError("Duplicate section IDs are not allowed")

        return v


# Standard response
class TestSectionResponse(TestSectionBase):
    id: uuid.UUID
    test_id: uuid.UUID
    section_type: SectionType
    created_at: AwareDatetime
    updated_at: AwareDatetime


# Learner-facing response
class TestSectionPublic(BaseModel):
    id: uuid.UUID
    title: str | None = None
    instruction: str | None = None
    duration_minutes: int | None = None
    total_marks: int | None = None
    display_order: int
    section_type: SectionType

    model_config = ConfigDict(from_attributes=True)


# Learner-facing full section
class TestSectionWithContent(TestSectionPublic):
    passages: list[PassageResponse] = Field(default_factory=list)
    question_groups: list[QuestionGroupWithQuestions] = Field(
        default_factory=list
    )
