import uuid

from datetime import datetime
from sqlalchemy import CheckConstraint
from sqlalchemy import ForeignKey, String, DateTime
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class UserActivityLogs(Base):

    __tablename__ = "user_activity_logs"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # Foreign Key
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id"),
        nullable=False
    )

    # Activity Type
    activity_type: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )

    # Related Entity ID
    entity_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True),
        nullable=True
    )

    # Activity Metadata
    activity_metadata: Mapped[dict | None] = mapped_column(
    "metadata",
    JSONB,
    nullable=True)

    # Creation Timestamp
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
    __table_args__ = (
    CheckConstraint(
        "activity_type ~ '^[a-z][a-z0-9_]*(\\.[a-z][a-z0-9_]*)*$'",
        name="check_user_activity_type_format",
    ),
    CheckConstraint(
        "metadata IS NULL OR octet_length(metadata::text) <= 4096",
        name="check_user_activity_metadata_size",
    ),
    )