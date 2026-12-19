import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, model_validator


class BookmarkBase(BaseModel):
    lesson_id: uuid.UUID | None = None
    sample_answer_id: uuid.UUID | None = None

    @model_validator(mode="after")
    def validate_bookmark_target(self):
        if (self.lesson_id is None) == (self.sample_answer_id is None):
            raise ValueError(
                "Exactly one of lesson_id or sample_answer_id must be provided."
            )
        return self


class BookmarkCreate(BookmarkBase):
    pass


class BookmarkResponse(BookmarkBase):
    id: uuid.UUID
    user_id: uuid.UUID
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
