import uuid

from pydantic import BaseModel, ConfigDict, Field


# Admin only: question_id comes from the URL
class QuestionTagCreate(BaseModel):
    tag_id: uuid.UUID


# Admin only: replace all tags of a question in one request
class QuestionTagSet(BaseModel):
    tag_ids: list[uuid.UUID] = Field(max_length=20)


class QuestionTagResponse(BaseModel):
    question_id: uuid.UUID
    tag_id: uuid.UUID

    model_config = ConfigDict(from_attributes=True)
