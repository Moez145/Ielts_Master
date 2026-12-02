import uuid
from datetime import datetime

from sqlalchemy import (
    ForeignKey,
    String,
    Float,
    DateTime,
    CheckConstraint
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class ScoreHistory(Base):
    __tablename__ = "score_history"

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

    # IELTS Skill
    skill: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    # IELTS Band Score
    band_score: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    # Score Source Information
    source_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    source_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True),
        nullable=True
    )

    # Timestamp
    recorded_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
        index=True
    )

    # Database Constraints
    __table_args__ = (
        CheckConstraint(
            "band_score >= 0 AND band_score <= 9",
            name="check_score_history_band"
        ),
        CheckConstraint(
            "skill IN ('listening', 'reading', 'writing', 'speaking', 'overall')",
            name="check_score_history_skill"
        ),
        CheckConstraint(
            "source_type IN ('practice_test', 'mock_test', 'ai_evaluation', 'manual')",
            name="check_score_history_source_type"
        ),
    )