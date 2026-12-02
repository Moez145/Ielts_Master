import uuid
from datetime import datetime
from question_media_Assets import QuestionMediaAssetDetail
from pydantic import BaseModel, ConfigDict, Field


class PassageBase(BaseModel):
    title: str | None = Field(default=None, max_length=255)
    content: str = Field(min_length=1, max_length=50000)
    passage_type: str = Field(min_length=1, max_length=50)
    display_order: int = Field(default=0, ge=0)

    model_config = ConfigDict(from_attributes=True)


# Admin only. section_id comes from the URL, word_count is computed server-side
class PassageCreate(PassageBase):
    pass


# Admin only
class PassageUpdate(BaseModel):
    title: str | None = Field(default=None, max_length=255)
    content: str | None = Field(default=None, min_length=1, max_length=50000)
    passage_type: str | None = Field(default=None, min_length=1, max_length=50)
    display_order: int | None = Field(default=None, ge=0)


class PassageResponse(PassageBase):
    id: uuid.UUID
    section_id: uuid.UUID
    word_count: int = Field(ge=0)
    created_at: datetime
    updated_at: datetime


# Learner-facing: the passage plus its media, built in the route because URLs are signed
class PassageWithMedia(PassageResponse):
    media: list["QuestionMediaAssetDetail"] = []