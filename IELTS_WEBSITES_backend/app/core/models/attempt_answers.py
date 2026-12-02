import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import (
    ForeignKey,
    Boolean,
    Float,
    DateTime,
    CheckConstraint,
    UniqueConstraint,
    Index
)
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class AttemptAnswer(Base):
    __tablename__ = "attempt_answers"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # Section Attempt Foreign Key
    section_attempt_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("section_attempts.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    # Question Foreign Key
    question_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("questions.id", ondelete="RESTRICT"),
        nullable=False,
        index=True
    )

    # Student Submitted Answer
    submitted_answer: Mapped[Any | None] = mapped_column(
        JSONB,
        nullable=True
    )

    # Evaluation Information
    is_correct: Mapped[bool | None] = mapped_column(
        Boolean,
        nullable=True
    )

    marks_awarded: Mapped[float] = mapped_column(
        Float,
        default=0.0,
        nullable=False
    )

    # Timestamps
    answered_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    __table_args__ = (
        CheckConstraint(
            "marks_awarded >= 0",
            name="check_attempt_answer_marks"
        ),
        UniqueConstraint(
            "section_attempt_id",
            "question_id",
            name="uq_section_attempt_question"
        ),
        Index(
            "ix_attempt_answers_section_question",
            "section_attempt_id",
            "question_id"
        ),
    )