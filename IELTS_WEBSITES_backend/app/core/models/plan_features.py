import uuid

from sqlalchemy import (
    ForeignKey,
    String,
    Boolean,
    Integer,
    UniqueConstraint,
    CheckConstraint
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class PlanFeature(Base):
    __tablename__ = "plan_features"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # Foreign Key
    plan_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("plans.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    # Feature Information
    feature_key: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    feature_name: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    # Feature Limit
    feature_limit: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    is_enabled: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )

    __table_args__ = (
        UniqueConstraint(
            "plan_id",
            "feature_key",
            name="uq_plan_feature"
        ),
        CheckConstraint(
            "feature_limit IS NULL OR feature_limit >= 0",
            name="check_plan_feature_limit"
        ),
    )