import uuid
from datetime import datetime
from typing import Literal, Self

from pydantic import BaseModel, ConfigDict, Field, model_validator

from IELTS_WEBSITES_backend.app.core.models.schemas.document_chunks import DocumentChunkResponse

SourceType = Literal["upload", "url", "manual"]
DocumentStatus = Literal["pending", "processing", "processed", "failed", "archived"]


class KnowledgeDocumentBase(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    source_type: SourceType
    source_url: str | None = Field(default=None, max_length=2048)

    model_config = ConfigDict(from_attributes=True)

    @model_validator(mode="after")
    def check_source_url(self) -> Self:
        if self.source_type == "url" and not self.source_url:
            raise ValueError("source_url is required when source_type is 'url'")
        if self.source_type != "url" and self.source_url is not None:
            raise ValueError("source_url is only allowed when source_type is 'url'")
        return self


# Admin only. storage_key and status are set server-side
class KnowledgeDocumentCreate(KnowledgeDocumentBase):
    pass


# Internal only: used by the ingestion service after the file is stored
class KnowledgeDocumentInternalCreate(KnowledgeDocumentBase):
    storage_key: str = Field(min_length=1, max_length=500)


# Admin only
class KnowledgeDocumentUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    document_status: Literal["archived", "pending"] | None = None


# Internal only: used by the ingestion pipeline to report progress
class KnowledgeDocumentStatusUpdate(BaseModel):
    document_status: DocumentStatus


class KnowledgeDocumentResponse(BaseModel):
    id: uuid.UUID
    title: str
    source_type: SourceType
    source_url: str | None = None
    document_status: DocumentStatus
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# Admin detail view, reusing DocumentChunkResponse from earlier
class KnowledgeDocumentWithChunks(KnowledgeDocumentResponse):
    chunks: list["DocumentChunkResponse"] = []