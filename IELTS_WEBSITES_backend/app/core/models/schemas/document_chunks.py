import uuid
from datetime import datetime
from typing import Any, Self

from pydantic import (
    AliasChoices,
    BaseModel,
    ConfigDict,
    Field,
    model_validator,
)


class DocumentChunkBase(BaseModel):
    chunk_index: int = Field(ge=0)
    content: str = Field(min_length=1)
    total_count: int = Field(gt=0)

    # DB column is "metadata", the ORM attribute is "chunk_metadata"
    chunk_metadata: dict[str, Any] | None = Field(
        default=None,
        validation_alias=AliasChoices("chunk_metadata", "metadata"),
        serialization_alias="metadata",
    )

    model_config = ConfigDict(from_attributes=True, populate_by_name=True)

    @model_validator(mode="after")
    def check_index_within_total(self) -> Self:
        if self.chunk_index >= self.total_count:
            raise ValueError("chunk_index must be less than total_count")
        return self


class DocumentChunkCreate(DocumentChunkBase):
    # document_id is set server-side, not accepted from the client
    pass


class DocumentChunkResponse(DocumentChunkBase):
    id: uuid.UUID
    document_id: uuid.UUID
    created_at: datetime