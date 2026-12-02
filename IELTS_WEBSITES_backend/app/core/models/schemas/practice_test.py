import uuid
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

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


# Admin only: created_by comes from the token, version starts at 1
class PracticeTestCreate(PracticeTestBase):
    is_published: bool = False


# Admin only: skill_type is immutable, version is bumped by the server
class PracticeTestUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = None
    difficulty: TestDifficulty | None = None
    duration_minutes: int | None = Field(default=None, gt=0, le=300)
    total_marks: int | None = Field(default=None, gt=0)
    is_published: bool | None = None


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


# Admin view: adds publication state and author
class PracticeTestAdminResponse(PracticeTestResponse):
    is_published: bool
    created_by: uuid.UUID