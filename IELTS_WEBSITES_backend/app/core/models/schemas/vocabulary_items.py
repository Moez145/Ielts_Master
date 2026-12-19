import uuid
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

VocabDifficulty = Literal["beginner", "intermediate", "advanced"]


def _clean(v: str | None) -> str | None:
    if v is None:
        return None
    v = " ".join(v.split())
    if not v:
        raise ValueError("cannot be blank")
    return v


class VocabularyItemBase(BaseModel):
    word: str = Field(min_length=1, max_length=255)
    definition: str = Field(min_length=1, max_length=1000)
    example_sentence: str = Field(min_length=1, max_length=500)
    pronunciation: str = Field(min_length=1, max_length=255)
    difficulty: VocabDifficulty

    _clean_text = field_validator(
        "word", "definition", "example_sentence", "pronunciation"
    )(_clean)


# Admin only
class VocabularyItemCreate(VocabularyItemBase):
    pass


# Admin only
class VocabularyItemUpdate(BaseModel):
    word: str | None = Field(default=None, min_length=1, max_length=255)
    definition: str | None = Field(default=None, min_length=1, max_length=1000)
    example_sentence: str | None = Field(default=None, min_length=1, max_length=500)
    pronunciation: str | None = Field(default=None, min_length=1, max_length=255)
    difficulty: VocabDifficulty | None = None

    _clean_text = field_validator(
        "word", "definition", "example_sentence", "pronunciation"
    )(_clean)


class VocabularyItemResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    word: str
    definition: str
    example_sentence: str
    pronunciation: str
    difficulty: VocabDifficulty
    created_at: datetime