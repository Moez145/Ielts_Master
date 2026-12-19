import uuid
from datetime import datetime
from typing import Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
)

SkillType = Literal["listening", "reading", "writing", "speaking"]
TestDifficulty = Literal["beginner", "intermediate", "advanced"]


class PracticeTestBase(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    description: str | None = None
    skill_type: SkillType
    difficulty: TestDifficulty
    duration_minutes: int = Field(gt=0, le=300)
    total_marks: int = Field(gt=0)

    model_config = ConfigDict(from_attributes=True)

    @field_validator("title")
    @classmethod
    def validate_title(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Title cannot be blank")

        return value


# Admin only: created_by comes from authentication
class PracticeTestCreate(PracticeTestBase):
    is_published: bool = False


# Admin only: skill_type and version are immutable
class PracticeTestUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = None
    difficulty: TestDifficulty | None = None
    duration_minutes: int | None = Field(default=None, gt=0, le=300)
    total_marks: int | None = Field(default=None, gt=0)
    is_published: bool | None = None

    @field_validator("title")
    @classmethod
    def validate_title(cls, value: str | None) -> str | None:
        if value is None:
            return None

        value = value.strip()

        if not value:
            raise ValueError("Title cannot be blank")

        return value


# Learner-facing list view
class PracticeTestListItem(BaseModel):
    id: uuid.UUID
    title: str
    description: str | None = None
    skill_type: SkillType
    difficulty: TestDifficulty
    duration_minutes: int
    total_marks: int

    model_config = ConfigDict(from_attributes=True)


# Learner-facing detail view
class PracticeTestResponse(PracticeTestBase):
    id: uuid.UUID
    version: int = Field(ge=1)
    created_at: datetime
    updated_at: datetime


# Admin view
class PracticeTestAdminResponse(PracticeTestResponse):
    is_published: bool
    created_by: uuid.UUID
