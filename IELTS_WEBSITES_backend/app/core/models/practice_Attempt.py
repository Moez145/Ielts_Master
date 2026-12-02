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


class PracticeAttempt(Base):
    __tablename__ = "practice_attempts"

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

    test_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("practice_tests.id", ondelete="RESTRICT"),
        nullable=False,
        index=True
    )

    # Attempt Information
    attempt_number: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    status: Mapped[str] = mapped_column(
        String(30),
        default="in_progress",
        nullable=False
    )

    # Timestamps
    started_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    submitted_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    completed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    __table_args__ = (
        CheckConstraint(
            "attempt_number >= 1",
            name="check_practice_attempt_number"
        ),
        CheckConstraint(
            "status IN ('in_progress', 'submitted', 'completed', 'abandoned', 'timed_out')",
            name="check_practice_attempt_status"
        ),
        CheckConstraint(
            "submitted_at IS NULL OR submitted_at >= started_at",
            name="check_practice_attempt_submitted_at"
        ),
        CheckConstraint(
            "completed_at IS NULL OR completed_at >= started_at",
            name="check_practice_attempt_completed_at"
        ),
    )