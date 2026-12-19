import uuid
from datetime import datetime

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field


# Client-facing: the learner's answer. The server computes everything else.
class VocabularyReviewSubmit(BaseModel):
    vocabulary_item_id: uuid.UUID
    familiarity_level: int = Field(ge=0, le=5)  # self-rated recall quality


# Internal only: used when a word is first added to a learner's deck
class VocabularyReviewCreate(BaseModel):
    user_id: uuid.UUID
    vocabulary_item_id: uuid.UUID


class VocabularyReviewResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    vocabulary_item_id: uuid.UUID
    familiarity_level: int
    next_review_at: AwareDatetime
    last_review_at: AwareDatetime | None = None


# Learner-facing due queue: the review state joined with the word
class DueVocabularyItem(BaseModel):
    vocabulary_item_id: uuid.UUID
    word: str
    definition: str
    example_sentence: str
    pronunciation: str
    familiarity_level: int
    next_review_at: AwareDatetime