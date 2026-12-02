import uuid
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class VocabularyItemBase(BaseModel):
    word: str = Field(..., min_length=1, max_length=255)
    definition: str = Field(..., min_length=1, max_length=255)
    example_sentence: str = Field(..., min_length=1, max_length=255)
    pronunciation: str = Field(..., min_length=1, max_length=255)
    difficulty: Literal["beginner", "intermediate", "advanced"] | str = Field(
        ...,
        min_length=1,
        max_length=30,
    )


class VocabularyItemCreate(VocabularyItemBase):
    pass


class VocabularyItemUpdate(BaseModel):
    word: str | None = Field(default=None, min_length=1, max_length=255)
    definition: str | None = Field(default=None, min_length=1, max_length=255)
    example_sentence: str | None = Field(default=None, min_length=1, max_length=255)
    pronunciation: str | None = Field(default=None, min_length=1, max_length=255)
    difficulty: Literal["beginner", "intermediate", "advanced"] | str | None = Field(
        default=None,
        min_length=1,
        max_length=30,
    )


class VocabularyItemResponse(VocabularyItemBase):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    created_at: datetime