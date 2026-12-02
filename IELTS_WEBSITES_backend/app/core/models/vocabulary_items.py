import uuid
from datetime import datetime

from sqlalchemy import String, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class VocabularyItem(Base):
    __tablename__ = "vocabulary_items"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # Vocabulary Information
    word: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        index=True
    )

    definition: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    example_sentence: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    pronunciation: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    difficulty: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    # Timestamp
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )