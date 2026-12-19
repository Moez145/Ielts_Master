import math
import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator

EMBEDDING_DIM = 1536


class EmbeddingRecordBase(BaseModel):
    chunk_id: uuid.UUID
    embedding_model: str = Field(min_length=1, max_length=255)

    model_config = ConfigDict(from_attributes=True)


class EmbeddingRecordCreate(EmbeddingRecordBase):
    embedding: list[float]

    @field_validator("embedding")
    @classmethod
    def check_embedding(cls, v: list[float]) -> list[float]:
        if len(v) != EMBEDDING_DIM:
            raise ValueError(
                f"embedding must have {EMBEDDING_DIM} dimensions"
            )

        if not all(math.isfinite(value) for value in v):
            raise ValueError("embedding values must be finite numbers")

        return v


class EmbeddingRecordResponse(EmbeddingRecordBase):
    id: uuid.UUID
    created_at: datetime


class EmbeddingRecordInDB(EmbeddingRecordResponse):
    embedding: list[float]