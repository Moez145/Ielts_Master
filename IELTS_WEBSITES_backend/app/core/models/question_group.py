import uuid
from datetime import datetime

from sqlalchemy import (
    ForeignKey,
    String,
    Integer,
    DateTime,
    Text,
    CheckConstraint
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class QuestionGroup(Base):
    __tablename__ = "question_groups"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # Foreign Key: Test Section
    section_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("test_sections.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    # Foreign Key: Passage (Optional)
    passage_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("passages.id", ondelete="SET NULL"),
        nullable=True
    )

    # Group Information
    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    instruction: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    group_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    # Display Order
    display_order: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0
    )

    # Timestamp
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    __table_args__ = (
        CheckConstraint(
            "display_order >= 0",
            name="check_question_group_display_order"
        ),
    )