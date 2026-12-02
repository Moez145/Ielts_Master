import uuid
from datetime import datetime

from sqlalchemy import (
    ForeignKey,
    Float,
    Integer,
    DateTime,
    CheckConstraint,
    UniqueConstraint
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class AttemptResult(Base):
    __tablename__ = "attempt_results"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # Practice Attempt Foreign Key
    attempt_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("practice_attempts.id", ondelete="CASCADE"),
        nullable=False,
        unique=True
    )

    # IELTS Skill Scores
    listening_band: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    reading_band: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    writing_band: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    speaking_band: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    overall_band: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    # Total Correct Answers
    total_correct_answers: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False
    )

    # Evaluation Timestamp
    evaluated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    __table_args__ = (
        CheckConstraint(
            "listening_band BETWEEN 0 AND 9",
            name="check_attempt_listening_band"
        ),
        CheckConstraint(
            "reading_band BETWEEN 0 AND 9",
            name="check_attempt_reading_band"
        ),
        CheckConstraint(
            "writing_band BETWEEN 0 AND 9",
            name="check_attempt_writing_band"
        ),
        CheckConstraint(
            "speaking_band BETWEEN 0 AND 9",
            name="check_attempt_speaking_band"
        ),
        CheckConstraint(
            "overall_band BETWEEN 0 AND 9",
            name="check_attempt_overall_band"
        ),
        CheckConstraint(
            "total_correct_answers >= 0",
            name="check_attempt_correct_answers"
        ),
    )