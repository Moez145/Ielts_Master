import uuid
from datetime import datetime

from sqlalchemy import (
    ForeignKey,
    String,
    Integer,
    DateTime,
    UniqueConstraint,
    CheckConstraint,
    Text
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class QuestionOption(Base):
    __tablename__ = "question_options"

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
        nullable=False,
        index=True
    )

    # Option Information
    option_label: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    option_text: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    # Display Order
    display_order: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    # Timestamp
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    # Database Constraints
    __table_args__ = (
        UniqueConstraint(
            "question_id",
            "option_label",
            name="uq_question_option_label"
        ),
        UniqueConstraint(
            "question_id",
            "display_order",
            name="uq_question_option_order"
        ),
        CheckConstraint(
            "display_order >= 0",
            name="check_question_option_order"
        ),
    )