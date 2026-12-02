import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import (
    ForeignKey,
    DateTime,
    Float,
    CheckConstraint,
    Index
)
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class ProgressSnapshot(Base):
    __tablename__ = "progress_snapshots"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # Foreign Key
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    # Snapshot Data
    snapshot_data: Mapped[dict[str, Any] | None] = mapped_column(
        JSONB,
        nullable=True
    )

    # IELTS Band Scores
    listening_band: Mapped[float | None] = mapped_column(
        Float,
        nullable=True
    )

    reading_band: Mapped[float | None] = mapped_column(
        Float,
        nullable=True
    )

    writing_band: Mapped[float | None] = mapped_column(
        Float,
        nullable=True
    )

    speaking_band: Mapped[float | None] = mapped_column(
        Float,
        nullable=True
    )

    overall_band: Mapped[float | None] = mapped_column(
        Float,
        nullable=True
    )

    # Snapshot Timestamp
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    __table_args__ = (
        CheckConstraint(
            "listening_band IS NULL OR "
            "(listening_band >= 0 AND listening_band <= 9)",
            name="check_snapshot_listening_band"
        ),
        CheckConstraint(
            "reading_band IS NULL OR "
            "(reading_band >= 0 AND reading_band <= 9)",
            name="check_snapshot_reading_band"
        ),
        CheckConstraint(
            "writing_band IS NULL OR "
            "(writing_band >= 0 AND writing_band <= 9)",
            name="check_snapshot_writing_band"
        ),
        CheckConstraint(
            "speaking_band IS NULL OR "
            "(speaking_band >= 0 AND speaking_band <= 9)",
            name="check_snapshot_speaking_band"
        ),
        CheckConstraint(
            "overall_band IS NULL OR "
            "(overall_band >= 0 AND overall_band <= 9)",
            name="check_snapshot_overall_band"
        ),
        Index(
            "ix_progress_snapshots_user_created",
            "user_id",
            "created_at"
        ),
    )