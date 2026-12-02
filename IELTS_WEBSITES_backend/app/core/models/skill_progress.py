import uuid
from datetime import datetime

from sqlalchemy import ForeignKey, String, Float, Integer, DateTime
from sqlalchemy import CheckConstraint, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class SkillProgress(Base):
    __tablename__ = "skill_progress"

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

    # Band Progress
    current_band: Mapped[float] = mapped_column(
        Float,
        default=0.0,
        nullable=False
    )

    target_band: Mapped[float] = mapped_column(
        Float,
        default=5.0,
        nullable=False
    )

    # Practice Statistics
    total_practice_sessions: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False
    )

    # Timestamp
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    # Database Constraints
    __table_args__ = (
        UniqueConstraint(
            "user_id",
            "skill",
            name="uq_user_skill_progress"
        ),
        CheckConstraint(
            "skill IN ('listening', 'reading', 'writing', 'speaking')",
            name="check_ielts_skill"
        ),
        CheckConstraint(
            "current_band >= 0 AND current_band <= 9",
            name="check_current_band"
        ),
        CheckConstraint(
            "target_band >= 0 AND target_band <= 9",
            name="check_target_band"
        ),
        CheckConstraint(
            "total_practice_sessions >= 0",
            name="check_total_practice_sessions"
        ),
    )