import uuid
from datetime import date

from sqlalchemy import (
    ForeignKey,
    String,
    Date,
    Integer,
    Text,
    CheckConstraint
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class StudyPlanTask(Base):
    __tablename__ = "study_plan_tasks"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # Foreign Key
    study_plan_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("study_plans.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    # Task Information
    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # Task Classification
    skill: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    task_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    # Scheduling
    scheduled_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    estimated_minutes: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    display_order: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    # Task Status
    status: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        default="pending"
    )

    # Database Constraints
    __table_args__ = (
        CheckConstraint(
            "estimated_minutes > 0",
            name="check_task_estimated_minutes"
        ),
        CheckConstraint(
            "display_order >= 0",
            name="check_task_display_order"
        ),
        CheckConstraint(
            "skill IN ('listening', 'reading', 'writing', 'speaking', 'vocabulary', 'grammar')",
            name="check_study_task_skill"
        ),
        CheckConstraint(
            "status IN ('pending', 'in_progress', 'completed', 'skipped')",
            name="check_study_task_status"
        ),
    )