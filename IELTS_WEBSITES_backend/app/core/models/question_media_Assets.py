import uuid

from sqlalchemy import ForeignKey, String, Integer, CheckConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class QuestionMediaAsset(Base):
    __tablename__ = "question_media_assets"

    # Foreign Key + Composite Primary Key
    question_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("questions.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False
    )

    # Foreign Key + Composite Primary Key
    media_asset_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("media_assets.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False
    )

    # Media Purpose
    purpose: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    # Display Order
    display_order: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0
    )

    # Database Constraint
    __table_args__ = (
        CheckConstraint(
            "display_order >= 0",
            name="check_question_media_display_order"
        ),
    )