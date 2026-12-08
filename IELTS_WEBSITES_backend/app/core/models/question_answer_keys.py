import uuid
from typing import Any
from datetime import datetime

from sqlalchemy import (
    ForeignKey,
    String,
    Boolean,
    DateTime,
    Integer,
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
        default=uuid.uuid4,
        nullable=False
    )

    # Foreign Key
    question_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("questions.id", ondelete="CASCADE"),
        nullable=False,
        index=True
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

    marking_rule: Mapped[Any | None] = mapped_column(
        JSONB,
        nullable=True
    )

    case_sensitive: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False
    )

    explanation: Mapped[str] = mapped_column(
        String(255),
        nullable=False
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