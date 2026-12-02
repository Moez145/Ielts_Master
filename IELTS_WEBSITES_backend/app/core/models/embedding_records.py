import uuid
from datetime import datetime

from pgvector.sqlalchemy import VECTOR
from sqlalchemy import (
    ForeignKey,
    String,
    DateTime,
    UniqueConstraint,
    Index
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class EmbeddingRecord(Base):
    __tablename__ = "embedding_records"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # Document Chunk Foreign Key
    chunk_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("document_chunks.id", ondelete="CASCADE"),
        nullable=False
    )

    # Embedding Model
    embedding_model: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    # Vector Embedding
    embedding: Mapped[list[float]] = mapped_column(
        VECTOR(1536),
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
            "chunk_id",
            "embedding_model",
            name="uq_embedding_chunk_model"
        ),
        Index(
            "ix_embedding_records_chunk_id",
            "chunk_id"
        ),
    )