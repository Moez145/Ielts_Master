import uuid
from datetime import datetime

from sqlalchemy import (
    String,
    DateTime,
    Text,
    CheckConstraint,
    Index
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class KnowledgeDocument(Base):
    __tablename__ = "knowledge_documents"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # Document Information
    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    source_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    source_url: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    storage_key: Mapped[str] = mapped_column(
        String(500),
        nullable=False,
        unique=True
    )

    # Processing Status
    document_status: Mapped[str] = mapped_column(
        String(30),
        default="pending",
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
            "source_type IN ('upload', 'url', 'manual')",
            name="check_knowledge_document_source_type"
        ),
        CheckConstraint(
            "document_status IN ('pending', 'processing', 'processed', 'failed', 'archived')",
            name="check_knowledge_document_status"
        ),
        Index(
            "ix_knowledge_documents_status",
            "document_status"
        ),
    )