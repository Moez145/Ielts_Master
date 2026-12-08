import uuid
from datetime import date, datetime
from sqlalchemy import Date, DateTime
from sqlalchemy import ForeignKey, String, DateTime, Float, Text, CheckConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class StudyPlan(Base):
    __tablename__ = "study_plans"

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

    # Study Plan Information
    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # Study Plan Dates
    start_date: Mapped[date] = mapped_column(
    Date,
    nullable=False
    )

    end_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    # IELTS Target
    target_band: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    # Plan Status
    status: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        default="active"
    )

    # Creation Timestamp
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    # Database Constraints
    __table_args__ = (
        CheckConstraint(
            "target_band >= 0 AND target_band <= 9",
            name="check_study_plan_target_band"
        ),
        CheckConstraint(
            "end_date >= start_date",
            name="check_study_plan_dates"
        ),
        CheckConstraint(
            "status IN ('active', 'completed', 'paused', 'cancelled')",
            name="check_study_plan_status"
        ),
    )