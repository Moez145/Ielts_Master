import uuid

from sqlalchemy import (
    ForeignKey,
    String,
    Integer,
    CheckConstraint
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class PassageMediaAsset(Base):
    __tablename__ = "passage_media_assets"

    # Composite Primary Key
    passage_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("passages.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False
    )

    media_asset_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("media_assets.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False
    )

    # Media Information
    purpose: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    display_order: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0
    )

    __table_args__ = (
        CheckConstraint(
            "display_order >= 0",
            name="check_passage_media_display_order"
        ),
    )