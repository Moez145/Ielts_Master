import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import (
    ForeignKey,
    Boolean,
    String,
    Integer,
    DateTime,
    Text,
    CheckConstraint,
    Index
)
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class QuestionAnswerKey(Base):
    __tablename__ = "question_answer_keys"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # Foreign Key
    question_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("questions.id", ondelete="CASCADE"),
        nullable=False
    )

    # Answer Information
    correct_answer: Mapped[Any] = mapped_column(
        JSONB,
        nullable=False
    )

    acceptable_answers: Mapped[Any | None] = mapped_column(
        JSONB,
        nullable=True
    )

    marking_rule: Mapped[dict[str, Any] | None] = mapped_column(
        JSONB,
        nullable=True
    )

    case_sensitive: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False
    )

    explanation: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # Version Management
    version: Mapped[int] = mapped_column(
        Integer,
        default=1,
        nullable=False
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )

    # Timestamps
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    __table_args__ = (
        CheckConstraint(
            "version >= 1",
            name="check_answer_key_version"
        ),
        Index(
            "ix_question_answer_keys_question_active",
            "question_id",
            "is_active"
        ),
    )