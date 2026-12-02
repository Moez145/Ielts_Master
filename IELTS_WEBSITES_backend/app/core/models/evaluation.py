import uuid
from datetime import datetime

from sqlalchemy import (
    ForeignKey,
    String,
    DateTime,
    Text,
    Float,
    CheckConstraint,
    Index
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Evaluation(Base):
    __tablename__ = "evaluations"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # Evaluation Run Foreign Key
    evaluation_run_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("evaluation_runs.id", ondelete="CASCADE"),
        nullable=False,
        unique=True
    )

    # User Foreign Key
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="RESTRICT"),
        nullable=False,
        index=True
    )

    # Task Information
    task_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    submitted_text: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # Speaking Audio
    audio_asset_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("media_assets.id", ondelete="SET NULL"),
        nullable=True
    )

    transcript: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # Evaluation Results
    task_response: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    overall_band: Mapped[float | None] = mapped_column(
        Float,
        nullable=True
    )

    feedback_summary: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # Timestamp
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    __table_args__ = (
        CheckConstraint(
            "overall_band IS NULL OR (overall_band >= 0 AND overall_band <= 9)",
            name="check_evaluation_overall_band"
        ),
        CheckConstraint(
            "task_type IN ('writing', 'speaking')",
            name="check_evaluation_task_type"
        ),
        Index(
            "ix_evaluations_user_created",
            "user_id",
            "created_at"
        ),
    )