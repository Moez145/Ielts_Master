import uuid
from datetime import datetime

from sqlalchemy import ForeignKey, String, DateTime, Text, CheckConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class SupportTicket(Base):
    __tablename__ = "support_tickets"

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

    # Ticket Information
    subject: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    description: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    # Ticket Status
    status: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        default="open"
    )

    # Ticket Priority
    priority: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        default="medium"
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

    # Database Constraints
    __table_args__ = (
       CheckConstraint(
            "char_length(btrim(subject)) >= 3 AND char_length(subject) <= 255",
            name="check_support_ticket_subject_length"
        ),
        CheckConstraint(
            "char_length(btrim(description)) >= 10 "
            "AND char_length(description) <= 10000",
            name="check_support_ticket_description_length"
        ),
    )