import uuid
from datetime import datetime

from sqlalchemy import (
    ForeignKey,
    String,
    Text,
    Integer,
    DateTime,
    CheckConstraint,
    Index
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class ChatMessage(Base):
    __tablename__ = "chat_messages"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # Chat Session Foreign Key
    session_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("chat_sessions.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    # Message Role
    role: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    # Message Content
    content: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    # Token Count
    token_count: Mapped[int] = mapped_column(
        Integer,
        default=0,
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
            "role IN ('user', 'assistant', 'system')",
            name="check_chat_message_role"
        ),
        CheckConstraint(
            "token_count >= 0",
            name="check_chat_message_token_count"
        ),
        Index(
            "ix_chat_messages_session_created",
            "session_id",
            "created_at"
        ),
    )