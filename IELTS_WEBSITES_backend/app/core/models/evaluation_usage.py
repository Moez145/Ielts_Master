import uuid
from datetime import datetime

from sqlalchemy import (
    ForeignKey,
    String,
    Integer,
    DateTime,
    CheckConstraint,
    Index
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class EvaluationUsage(Base):
    __tablename__ = "evaluation_usage"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # User Foreign Key
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="RESTRICT"),
        nullable=False,
        index=True
    )

    # Evaluation Foreign Key
    evaluation_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("evaluations.id", ondelete="SET NULL"),
        nullable=True,
        index=True
    )

    # Usage Information
    usage_type: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    units_used: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=1
    )

    # Timestamp
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    __table_args__ = (
        CheckConstraint(
            "units_used > 0",
            name="check_evaluation_usage_units"
        ),
        Index(
            "ix_evaluation_usage_user_created",
            "user_id",
            "created_at"
        ),
    )