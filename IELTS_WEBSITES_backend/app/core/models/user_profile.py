import uuid
from datetime import date, datetime
from sqlalchemy import CheckConstraint
from sqlalchemy import String, DateTime, ForeignKey, Float, Date
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class UserProfile(Base):
    __tablename__ = "user_profiles"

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
        unique=True,
        nullable=False
    )

    # Personal Information
    first_name: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )

    last_name: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )

    profile_picture_url: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    date_of_birth: Mapped[date | None] = mapped_column(
        Date,
        nullable=True
    )

    country: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )

    native_language: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )

    # IELTS Information
    target_band: Mapped[float | None] = mapped_column(
        Float,
        nullable=True
    )

    target_exam_date: Mapped[date | None] = mapped_column(
        Date,
        nullable=True
    )

    exam_type: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True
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
        "target_band IS NULL OR "
        "(target_band >= 0 AND target_band <= 9 "
        "AND target_band * 2 = ROUND(target_band * 2))",
        name="check_user_profile_target_band",
    ),
    CheckConstraint(
        "exam_type IS NULL OR "
        "exam_type IN ('Academic', 'General Training')",
        name="check_user_profile_exam_type",
    ),
    )