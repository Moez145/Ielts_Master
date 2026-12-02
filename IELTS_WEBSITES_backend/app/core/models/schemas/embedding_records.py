import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator

EMBEDDING_DIM = 1536


class EmbeddingRecordBase(BaseModel):
    chunk_id: uuid.UUID
    embedding_model: str = Field(min_length=1, max_length=255)

    model_config = ConfigDict(from_attributes=True)


# Internal only: written by your ingestion pipeline
class EmbeddingRecordCreate(EmbeddingRecordBase):
    embedding: list[float]

    @field_validator("embedding")
    @classmethod
    def check_dimension(cls, v: list[float]) -> list[float]:
        if len(v) != EMBEDDING_DIM:
            raise ValueError(f"embedding must have {EMBEDDING_DIM} dimensions")
        return v


# Safe to return from a route: no vector
class EmbeddingRecordResponse(EmbeddingRecordBase):
    id: uuid.UUID
    created_at: datetime


# Internal only: includes the vector, don't use as a response_model
class EmbeddingRecordInDB(EmbeddingRecordResponse):
    embedding: list[float]