import uuid
from datetime import datetime
from typing import Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
)

GrammarDifficulty = Literal["beginner", "intermediate", "advanced"]


class GrammarTopicBase(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    description: str = Field(min_length=1)
    content: str = Field(min_length=1)
    difficulty: GrammarDifficulty
    display_order: int = Field(default=0, ge=0)

    model_config = ConfigDict(from_attributes=True)

    @field_validator("title", "description", "content")
    @classmethod
    def strip_non_blank(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Field cannot be blank or whitespace only")

        return value


# Admin only
class GrammarTopicCreate(GrammarTopicBase):
    is_published: bool = False


# Admin only
class GrammarTopicUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = Field(default=None, min_length=1)
    content: str | None = Field(default=None, min_length=1)
    difficulty: GrammarDifficulty | None = None
    display_order: int | None = Field(default=None, ge=0)
    is_published: bool | None = None

    model_config = ConfigDict(from_attributes=True)

    @field_validator("title", "description", "content")
    @classmethod
    def strip_optional_text(cls, value: str | None) -> str | None:
        if value is None:
            return None

        value = value.strip()

        if not value:
            raise ValueError("Field cannot be blank or whitespace only")

        return value


# Learner-facing list view
class GrammarTopicListItem(BaseModel):
    id: uuid.UUID
    title: str
    description: str
    difficulty: GrammarDifficulty
    display_order: int

    model_config = ConfigDict(from_attributes=True)


# Learner-facing detail view
class GrammarTopicResponse(GrammarTopicBase):
    id: uuid.UUID
    is_published: bool
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
