import uuid
from datetime import date, datetime

from sqlalchemy import (
    ForeignKey,
    String,
    Date,
    DateTime,
    Float,
    Boolean,
    Text,
    CheckConstraint
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class StudyGoal(Base):
    __tablename__ = "study_goals"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # Foreign Key
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    # Goal Information
    title: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # Goal Progress
    target_value: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    current_value: Mapped[float] = mapped_column(
        Float,
        nullable=False,
        default=0
    )

    # Goal Dates
    start_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    target_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    # Goal Status
    status: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        default="active"
    )

    # Timestamp
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    # Database Constraints
    __table_args__ = (
        CheckConstraint(
            "target_value > 0",
            name="check_study_goal_target"
        ),
        CheckConstraint(
            "current_value >= 0",
            name="check_study_goal_current"
        ),
        CheckConstraint(
            "target_date >= start_date",
            name="check_study_goal_dates"
        ),
        CheckConstraint(
            "status IN ('active', 'completed', 'paused', 'cancelled')",
            name="check_study_goal_status"
        ),
    )