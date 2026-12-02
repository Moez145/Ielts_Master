import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import (
    String,
    DateTime,
    UniqueConstraint,
    Index
)
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class PaymentWebhookEvent(Base):
    __tablename__ = "payment_webhook_events"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # Provider Information
    provider: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    provider_event_id: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    event_type: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    # Original Webhook Payload
    payload: Mapped[dict[str, Any]] = mapped_column(
        JSONB,
        nullable=False
    )

    # Processing Information
    processed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    __table_args__ = (
        UniqueConstraint(
            "provider",
            "provider_event_id",
            name="uq_provider_event"
        ),
        Index(
            "ix_webhook_events_created_at",
            "created_at"
        ),
    )