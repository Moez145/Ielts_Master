import uuid
from datetime import datetime

from sqlalchemy import (
    ForeignKey,
    String,
    DateTime,
    Integer,
    CheckConstraint
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class SectionAttempt(Base):
    __tablename__ = "section_attempts"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # Foreign Keys
    attempt_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("test_attempts.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    section_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("test_sections.id"),
        nullable=False,
        index=True
    )

    # Attempt Timestamps
    started_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    submitted_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    # Time Tracking
    time_spent_seconds: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0
    )

    # Attempt Status
    status: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        default="in_progress"
    )

    # Database Constraints
    __table_args__ = (
        CheckConstraint(
            "time_spent_seconds >= 0",
            name="check_section_time_spent"
        ),
        CheckConstraint(
            "submitted_at IS NULL OR submitted_at >= started_at",
            name="check_section_attempt_dates"
        ),
        CheckConstraint(
            "status IN ('in_progress', 'submitted', 'timed_out')",
            name="check_section_attempt_status"
        ),
    )