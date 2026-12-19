import uuid
from datetime import datetime
from typing import Annotated, Literal, Self

from pydantic import BaseModel, ConfigDict, Field, model_validator

# Sample answers only make sense for the human-scored skills
SampleSkill = Literal["writing", "speaking"]
SampleTaskType = Literal["task_1", "task_2", "part_1", "part_2", "part_3"]
Band = Annotated[float, Field(ge=0, le=9, multiple_of=0.5)]

VALID_TASKS: dict[str, set[str]] = {
    "writing": {"task_1", "task_2"},
    "speaking": {"part_1", "part_2", "part_3"},
}


class SampleAnswerBase(BaseModel):
    skill: SampleSkill
    task_type: SampleTaskType
    title: str = Field(min_length=1, max_length=255)
    answer_text: str = Field(min_length=1, max_length=20000)
    band_score: Band
    examiner_feedback: str | None = None

    model_config = ConfigDict(from_attributes=True)

    @model_validator(mode="after")
    def check_task_matches_skill(self) -> Self:
        if self.task_type not in VALID_TASKS[self.skill]:
            raise ValueError(f"task_type '{self.task_type}' is not valid for {self.skill}")
        return self


# Admin only
class SampleAnswerCreate(SampleAnswerBase):
    pass


# Admin only: all-optional, so the skill/task check runs in the route
class SampleAnswerUpdate(BaseModel):
    skill: SampleSkill | None = None
    task_type: SampleTaskType | None = None
    title: str | None = Field(default=None, min_length=1, max_length=255)
    answer_text: str | None = Field(default=None, min_length=1, max_length=20000)
    band_score: Band | None = None
    examiner_feedback: str | None = None


# Learner-facing list view: no answer text or feedback
class SampleAnswerListItem(BaseModel):
    id: uuid.UUID
    skill: SampleSkill
    task_type: SampleTaskType
    title: str
    band_score: float

    model_config = ConfigDict(from_attributes=True)


# Learner-facing detail view
class SampleAnswerResponse(SampleAnswerBase):
    id: uuid.UUID
    created_at: datetime
