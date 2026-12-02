import uuid
from datetime import datetime

from sqlalchemy import ForeignKey, String, DateTime, Integer, Text, CheckConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class StudySession(Base):
    __tablename__ = "study_sessions"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # Foreign Keys
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    task_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("study_plan_tasks.id", ondelete="SET NULL"),
        nullable=True,
        index=True
    )

    # Study Information
    skill: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True
    )

    # Session Timestamps
    started_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    ended_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    # Duration
    duration_seconds: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0
    )

    # Notes
    notes: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # Database Constraints
    __table_args__ = (
        CheckConstraint(
            "duration_seconds >= 0",
            name="check_study_session_duration"
        ),
        CheckConstraint(
            "ended_at IS NULL OR ended_at >= started_at",
            name="check_study_session_dates"
        ),
    )