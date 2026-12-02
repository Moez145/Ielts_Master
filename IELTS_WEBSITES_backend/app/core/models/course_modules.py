import uuid

from sqlalchemy import (
    ForeignKey,
    String,
    Text,
    Integer,
    CheckConstraint,
    UniqueConstraint
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class CourseModule(Base):
    __tablename__ = "course_modules"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # Course Foreign Key
    course_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("courses.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    # Module Information
    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # Module Ordering
    display_order: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0
    )

    __table_args__ = (
        CheckConstraint(
            "display_order >= 0",
            name="check_course_module_display_order"
        ),
        UniqueConstraint(
            "course_id",
            "display_order",
            name="uq_course_module_display_order"
        ),
    )