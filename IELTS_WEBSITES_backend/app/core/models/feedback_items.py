import uuid
from datetime import datetime

from sqlalchemy import (
    ForeignKey,
    String,
    DateTime,
    Text,
    CheckConstraint,
    Index
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class FeedbackItem(Base):
    __tablename__ = "feedback_items"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # Evaluation Foreign Key
    evaluation_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("evaluation_runs.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    # Feedback Category
    category: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    # Original and Suggested Text
    original_text: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    suggested_text: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    explanation: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    # Feedback Severity
    severity: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    # Timestamp
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    __table_args__ = (
        CheckConstraint(
            "severity IN ('low', 'medium', 'high')",
            name="check_feedback_severity"
        ),
        Index(
            "ix_feedback_evaluation_category",
            "evaluation_id",
            "category"
        ),
    )