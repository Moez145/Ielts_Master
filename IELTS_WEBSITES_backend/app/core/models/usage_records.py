import uuid
from datetime import datetime
from sqlalchemy import CheckConstraint
from sqlalchemy import ForeignKey, String, Integer, DateTime, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class UsageRecord(Base):
    __tablename__ = "usage_records"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # Foreign Keys
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    plan_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("plans.id"),
        nullable=False,
        index=True
    )

    # Feature Information
    feature_key: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    # Usage Information
    usage_count: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0
    )

    period_start: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False
    )

    period_end: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False
    )

    # Timestamp
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    # Prevent duplicate usage records for the same period and feature
    __table_args__ = (
    UniqueConstraint(
        "user_id",
        "plan_id",
        "feature_key",
        "period_start",
        "period_end",
        name="uq_usage_record_period",
    ),
    CheckConstraint(
        "usage_count >= 0",
        name="check_usage_record_count",
    ),
    CheckConstraint(
        "period_end > period_start",
        name="check_usage_record_period",
    ),
    )