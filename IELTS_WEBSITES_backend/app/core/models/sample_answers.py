import uuid
from datetime import datetime

from sqlalchemy import (
    String,
    Float,
    Text,
    DateTime,
    CheckConstraint
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class SampleAnswer(Base):
    __tablename__ = "sample_answers"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # IELTS Skill
    skill: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    # Task Information
    task_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    # Sample Answer
    answer_text: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    # IELTS Band Score
    band_score: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    # Examiner Feedback
    examiner_feedback: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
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
            "skill IN ('listening', 'reading', 'writing', 'speaking')",
            name="check_sample_answer_skill"
        ),
        CheckConstraint(
            "band_score >= 0 AND band_score <= 9",
            name="check_sample_answer_band"
        ),
    )