import uuid
from datetime import datetime
from typing import Literal, Self

from pydantic import BaseModel, ConfigDict, Field, model_validator

ProgressStatus = Literal["not_started", "in_progress", "completed"]


class LessonProgressBase(BaseModel):
    status: ProgressStatus = "not_started"
    progress_percentage: float = Field(default=0.0, ge=0, le=100)

    model_config = ConfigDict(from_attributes=True)

    @model_validator(mode="after")
    def check_status_matches_percentage(self) -> Self:
        if self.status == "not_started" and self.progress_percentage != 0:
            raise ValueError("not_started requires progress_percentage of 0")
        if self.status == "completed" and self.progress_percentage != 100:
            raise ValueError("completed requires progress_percentage of 100")
        if self.status == "in_progress" and not (0 < self.progress_percentage < 100):
            raise ValueError("in_progress requires a percentage between 0 and 100")
        return self


# Client-facing: user_id comes from the token, lesson_id from the URL
class LessonProgressUpdate(LessonProgressBase):
    pass


class LessonProgressResponse(LessonProgressBase):
    id: uuid.UUID
    user_id: uuid.UUID
    lesson_id: uuid.UUID
    created_at: datetime
    updated_at: datetime