import uuid
from datetime import datetime

from sqlalchemy import (
    String,
    Boolean,
    DateTime,
    UniqueConstraint,
    Index
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class EvaluationModel(Base):
    __tablename__ = "evaluation_models"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # Model Information
    model_name: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    provider: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    model_version: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )

    evaluation_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    # Model Status
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )

    # Timestamp
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    __table_args__ = (
        UniqueConstraint(
            "provider",
            "model_name",
            "model_version",
            "evaluation_type",
            name="uq_evaluation_model_provider_version_type"
        ),
        Index(
            "ix_evaluation_models_active",
            "is_active"
        ),
    )