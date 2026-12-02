import uuid
from datetime import date
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

# Includes vocabulary and grammar, so this is not the four-skill SkillType
TaskSkill = Literal["listening", "reading", "writing", "speaking", "vocabulary", "grammar"]
# Adjust to the task kinds your planner produces
StudyTaskType = Literal[
    "lesson", "practice_test", "mock_test", "essay", "speaking_practice",
    "vocabulary_review", "grammar_exercise", "review",
]
TaskStatus = Literal["pending", "in_progress", "completed", "skipped"]


class StudyPlanTaskBase(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=2000)
    skill: TaskSkill
    task_type: StudyTaskType
    scheduled_date: date
    estimated_minutes: int = Field(gt=0, le=480)
    display_order: int = Field(default=0, ge=0)

    model_config = ConfigDict(from_attributes=True)


# Internal only: written by the planner. study_plan_id comes from the plan being built.
class StudyPlanTaskCreate(StudyPlanTaskBase):
    study_plan_id: uuid.UUID


# Client-facing PATCH: learners can only mark progress and reschedule
class StudyPlanTaskUserUpdate(BaseModel):
    status: TaskStatus | None = None
    scheduled_date: date | None = None


class StudyPlanTaskResponse(StudyPlanTaskBase):
    id: uuid.UUID
    study_plan_id: uuid.UUID
    status: TaskStatus


# Grouped view for a calendar or "this week" screen
class StudyPlanDay(BaseModel):
    date: date
    total_minutes: int
    completed_minutes: int
    tasks: list[StudyPlanTaskResponse]