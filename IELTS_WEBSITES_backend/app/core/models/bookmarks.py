import uuid
from datetime import datetime

from sqlalchemy import (ForeignKey,
    DateTime,
    CheckConstraint,
    UniqueConstraint,
    Index
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Bookmark(Base):
    __tablename__ = "bookmarks"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # User Foreign Key
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False
    )

    # Lesson Foreign Key
    lesson_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("lessons.id", ondelete="CASCADE"),
        nullable=True
    )

    # Sample Answer Foreign Key
    sample_answer_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("sample_answers.id", ondelete="CASCADE"),
        nullable=True
    )

    # Timestamp
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    __table_args__ = (
        CheckConstraint(
            "(lesson_id IS NOT NULL AND sample_answer_id IS NULL) "
            "OR (lesson_id IS NULL AND sample_answer_id IS NOT NULL)",
            name="check_bookmark_target"
        ),
        UniqueConstraint(
            "user_id",
            "lesson_id",
            name="uq_bookmark_user_lesson"
        ),
        UniqueConstraint(
            "user_id",
            "sample_answer_id",
            name="uq_bookmark_user_sample_answer"
        ),
        Index(
            "ix_bookmarks_user_created",
            "user_id",
            "created_at"
        ),
    )