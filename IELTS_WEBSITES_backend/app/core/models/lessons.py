import uuid
from datetime import datetime

from sqlalchemy import (
    ForeignKey,
    String,
    Boolean,
    DateTime,
    Integer,
    Text,
    CheckConstraint
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Lesson(Base):
    __tablename__ = "lessons"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # Module Foreign Key
    module_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("modules.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    # Instructor / Creator Foreign Key
    created_by: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True
    )

    # Lesson Information
    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    lesson_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    content: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    # Lesson Duration
    duration_minutes: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    # Display Information
    display_order: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False
    )

    is_published: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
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
            "duration_minutes > 0",
            name="check_lesson_duration"
        ),
        CheckConstraint(
            "display_order >= 0",
            name="check_lesson_display_order"
        ),
    )