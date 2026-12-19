import uuid
from datetime import datetime
from typing import Literal, Self

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
    model_validator,
)

from app.core.models.schemas.document_chunks import DocumentChunkResponse


SourceType = Literal["upload", "url", "manual"]

DocumentStatus = Literal[
    "pending",
    "processing",
    "processed",
    "failed",
    "archived",
]


class KnowledgeDocumentBase(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    source_type: SourceType
    source_url: str | None = Field(default=None, max_length=2048)

    model_config = ConfigDict(from_attributes=True)

    @field_validator("title")
    @classmethod
    def validate_title(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("title cannot be blank")

        return value

    @model_validator(mode="after")
    def check_source_url(self) -> Self:
        if self.source_type == "url":
            if self.source_url is None or not self.source_url.strip():
                raise ValueError(
                    "source_url is required when source_type is 'url'"
                )

        elif self.source_url is not None:
            raise ValueError(
                "source_url is only allowed when source_type is 'url'"
            )

        return self


# Admin only. storage_key and status are set server-side
class KnowledgeDocumentCreate(KnowledgeDocumentBase):
    pass


# Internal only: used by the ingestion service after the file is stored
class KnowledgeDocumentInternalCreate(KnowledgeDocumentBase):
    storage_key: str = Field(min_length=1, max_length=500)

    @field_validator("storage_key")
    @classmethod
    def validate_storage_key(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("storage_key cannot be blank")

        return value


# Admin only
class KnowledgeDocumentUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    document_status: Literal["archived", "pending"] | None = None

    model_config = ConfigDict(from_attributes=True)

    @field_validator("title")
    @classmethod
    def validate_optional_title(cls, value: str | None) -> str | None:
        if value is None:
            return None

        value = value.strip()

        if not value:
            raise ValueError("title cannot be blank")

        return value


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


# Admin detail view
class KnowledgeDocumentWithChunks(KnowledgeDocumentResponse):
    chunks: list[DocumentChunkResponse] = Field(default_factory=list)
