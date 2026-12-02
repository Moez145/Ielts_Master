import uuid
from sqlalchemy import ForeignKey, String, DateTime
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database import Base


class answer_events(Base):

    __tablename__ = "answer_events"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        nullable=False
    )

    attempt_answer_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("attempt_answers.id"),
        nullable=False
    )

    previous_answer: Mapped[dict | None] = mapped_column(
        JSONB,
        nullable=True
    )

    new_answer: Mapped[dict | None] = mapped_column(
        JSONB,
        nullable=True
    )

    event_type: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    created_at: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )