import uuid
from datetime import datetime

from sqlalchemy import ForeignKey, String, Integer, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import ForeignKey, String, Integer, DateTime, Text, CheckConstraint
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class TestSection(Base):
    __tablename__ = "test_sections"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # Foreign Key
    test_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("practice_tests.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    # Section Information
    section_type: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    title: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    instruction: Mapped[str | None] = mapped_column(
    Text,
    nullable=True
    )

    # Section Configuration
    duration_minutes: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    total_marks: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    display_order: Mapped[int] = mapped_column(
        Integer,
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
    __table_args__ = (
    CheckConstraint(
        "section_type IN ('listening', 'reading', 'writing', 'speaking')",
        name="check_test_section_type",
    ),
    CheckConstraint(
        "duration_minutes IS NULL OR duration_minutes BETWEEN 1 AND 300",
        name="check_test_section_duration",
    ),
    CheckConstraint(
        "total_marks IS NULL OR total_marks > 0",
        name="check_test_section_total_marks",
    ),
    CheckConstraint(
        "display_order >= 0",
        name="check_test_section_display_order",
    ),
    )