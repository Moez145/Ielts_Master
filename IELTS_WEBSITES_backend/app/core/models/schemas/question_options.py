import re
import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator

LABEL_PATTERN = re.compile(r"^[A-Za-z0-9]{1,5}$")


class QuestionOptionBase(BaseModel):
    option_label: str = Field(min_length=1, max_length=20)
    option_text: str = Field(min_length=1)
    display_order: int = Field(ge=0)

    model_config = ConfigDict(from_attributes=True)

    @field_validator("option_label")
    @classmethod
    def check_label(cls, v: str) -> str:
        v = v.strip().upper()
        if not LABEL_PATTERN.match(v):
            raise ValueError("option_label must be 1-5 letters or digits, e.g. 'A' or 'iv'")
        return v


# Admin only: question_id comes from the URL
class QuestionOptionCreate(QuestionOptionBase):
    pass


# Admin only: option_label is immutable because answer keys refer to it
class QuestionOptionUpdate(BaseModel):
    option_text: str | None = Field(default=None, min_length=1)
    display_order: int | None = Field(default=None, ge=0)


# Admin bulk create: set all options of a question in one request
class QuestionOptionBulkCreate(BaseModel):
    options: list[QuestionOptionCreate] = Field(min_length=2, max_length=26)


class QuestionOptionResponse(QuestionOptionBase):
    id: uuid.UUID
    question_id: uuid.UUID
    created_at: datetime


# Learner-facing: no timestamps or question_id, since options are nested in a question
class QuestionOptionPublic(BaseModel):
    id: uuid.UUID
    option_label: str
    option_text: str
    display_order: int

    model_config = ConfigDict(from_attributes=True)
