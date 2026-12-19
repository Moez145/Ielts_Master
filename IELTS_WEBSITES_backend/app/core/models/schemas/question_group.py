import uuid
from datetime import datetime
from typing import Literal
from questions import QuestionAdminResponse
from pydantic import BaseModel, ConfigDict, Field

# Adjust to the IELTS question formats you support
GroupType = Literal[
    "multiple_choice",
    "true_false_not_given",
    "yes_no_not_given",
    "matching_headings",
    "matching_information",
    "matching_features",
    "sentence_completion",
    "summary_completion",
    "short_answer",
    "map_labelling",
]


class QuestionGroupBase(BaseModel):
    passage_id: uuid.UUID | None = None
    title: str = Field(min_length=1, max_length=255)
    instruction: str = Field(min_length=1)
    group_type: GroupType
    display_order: int = Field(default=0, ge=0)

    model_config = ConfigDict(from_attributes=True)


# Admin only: section_id comes from the URL
class QuestionGroupCreate(QuestionGroupBase):
    pass


# Admin only: group_type is immutable because its questions depend on it
class QuestionGroupUpdate(BaseModel):
    passage_id: uuid.UUID | None = None
    title: str | None = Field(default=None, min_length=1, max_length=255)
    instruction: str | None = Field(default=None, min_length=1)
    display_order: int | None = Field(default=None, ge=0)


class QuestionGroupResponse(QuestionGroupBase):
    id: uuid.UUID
    section_id: uuid.UUID
    created_at: datetime


# Learner-facing: the group with its questions, reusing a QuestionResponse
# schema once the Question model is shared. It must never include answer keys.
class QuestionGroupWithQuestions(QuestionGroupResponse):
    questions: list["QuestionAdminResponse"] = []
