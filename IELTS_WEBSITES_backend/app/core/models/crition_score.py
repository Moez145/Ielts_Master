import uuid
from datetime import datetime

from sqlalchemy import (
    ForeignKey,
    String,
    Float,
    Text,
    DateTime,
    CheckConstraint,
    UniqueConstraint
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class CriterionScore(Base):
    __tablename__ = "criterion_scores"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # Evaluation Foreign Key
    evaluation_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("evaluations.id", ondelete="CASCADE"),
        nullable=False
    )

    # Criterion Information
    criterion_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    band_score: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    explanation: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    __table_args__ = (
        CheckConstraint(
            "band_score >= 0 AND band_score <= 9",
            name="check_criterion_band_score"
        ),
        UniqueConstraint(
            "evaluation_id",
            "criterion_name",
            name="uq_evaluation_criterion"
        ),
    )