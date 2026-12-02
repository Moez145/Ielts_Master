import uuid
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from IELTS_WEBSITES_backend.app.core.models.schemas.passages import PassageResponse
from IELTS_WEBSITES_backend.app.core.models.schemas.question_group import QuestionGroupWithQuestions

# Adjust if section_type holds something else (for example "part_1")
SectionType = Literal["listening", "reading", "writing", "speaking"]


class TestSectionBase(BaseModel):
    title: str | None = Field(default=None, max_length=255)
    instruction: str | None = Field(default=None, max_length=5000)
    duration_minutes: int | None = Field(default=None, gt=0, le=300)
    total_marks: int | None = Field(default=None, gt=0)
    display_order: int = Field(ge=0)

    model_config = ConfigDict(from_attributes=True)


# Admin only: test_id comes from the URL
class TestSectionCreate(TestSectionBase):
    section_type: SectionType


# Admin only: section_type is immutable because questions and attempts depend on it
class TestSectionUpdate(BaseModel):
    title: str | None = Field(default=None, max_length=255)
    instruction: str | None = Field(default=None, max_length=5000)
    duration_minutes: int | None = Field(default=None, gt=0, le=300)
    total_marks: int | None = Field(default=None, gt=0)
    display_order: int | None = Field(default=None, ge=0)


# Admin bulk reorder: set the order of all sections of a test in one request
class TestSectionReorder(BaseModel):
    section_ids: list[uuid.UUID] = Field(min_length=1, max_length=20)


class TestSectionResponse(TestSectionBase):
    id: uuid.UUID
    test_id: uuid.UUID
    section_type: SectionType
    created_at: datetime
    updated_at: datetime


# Learner-facing: no timestamps
class TestSectionPublic(TestSectionBase):
    id: uuid.UUID
    section_type: SectionType


# Learner-facing full section, reusing schemas from earlier. It must never include answer keys.
class TestSectionWithContent(TestSectionPublic):
    passages: list["PassageResponse"] = []
    question_groups: list["QuestionGroupWithQuestions"] = []