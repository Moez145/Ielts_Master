import uuid
from datetime import date
from typing import Literal, Self

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
    model_validator,
)

TaskSkill = Literal[
    "listening",
    "reading",
    "writing",
    "speaking",
    "vocabulary",
    "grammar",
]

StudyTaskType = Literal[
    "lesson",
    "practice_test",
    "mock_test",
    "essay",
    "speaking_practice",
    "vocabulary_review",
    "grammar_exercise",
    "review",
]

TaskStatus = Literal[
    "pending",
    "in_progress",
    "completed",
    "skipped",
]


class StudyPlanTaskBase(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=2000)
    skill: TaskSkill
    task_type: StudyTaskType
    scheduled_date: date
    estimated_minutes: int = Field(gt=0, le=480)
    display_order: int = Field(default=0, ge=0)

    model_config = ConfigDict(from_attributes=True)

    @field_validator("title")
    @classmethod
    def validate_title(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Title cannot be blank")

        return value

    @field_validator("description")
    @classmethod
    def validate_description(cls, value: str | None) -> str | None:
        if value is None:
            return None

        value = value.strip()

        if not value:
            return None

        if len(value) > 2000:
            raise ValueError("Description cannot exceed 2000 characters")

        return value


# Internal only: created by the planner
class StudyPlanTaskCreate(StudyPlanTaskBase):
    study_plan_id: uuid.UUID


# Client-facing PATCH: learners can only update progress and schedule
class StudyPlanTaskUserUpdate(BaseModel):
    status: TaskStatus | None = None
    scheduled_date: date | None = None


# Standard task response
class StudyPlanTaskResponse(StudyPlanTaskBase):
    id: uuid.UUID
    study_plan_id: uuid.UUID
    status: TaskStatus


# Grouped view for calendar or weekly progress
class StudyPlanDay(BaseModel):
    date: date
    total_minutes: int = Field(ge=0)
    completed_minutes: int = Field(ge=0)
    tasks: list[StudyPlanTaskResponse] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_minutes(self) -> Self:
        calculated_total = sum(
            task.estimated_minutes for task in self.tasks
        )

        calculated_completed = sum(
            task.estimated_minutes
            for task in self.tasks
            if task.status == "completed"
        )

        if self.total_minutes != calculated_total:
            raise ValueError(
                "total_minutes must equal the sum of task estimated_minutes"
            )

        if self.completed_minutes != calculated_completed:
            raise ValueError(
                "completed_minutes must equal the estimated minutes "
                "of completed tasks"
            )

        return self
