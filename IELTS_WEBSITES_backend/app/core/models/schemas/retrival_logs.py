import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class RetrievalLogBase(BaseModel):
    chunk_id: uuid.UUID
    similarity_score: float = Field(ge=0, le=1)

    model_config = ConfigDict(from_attributes=True)


# Internal only: written by the RAG pipeline after each search
class RetrievalLogCreate(RetrievalLogBase):
    chat_message_id: uuid.UUID


# Admin list view: IDs and scores only, no chunk text
class RetrievalLogResponse(RetrievalLogBase):
    id: uuid.UUID
    chat_message_id: uuid.UUID
    created_at: datetime


# Admin detail view for debugging: includes the chunk text
class RetrievalLogAdminDetail(RetrievalLogResponse):
    document_id: uuid.UUID
    document_title: str
    chunk_index: int
    content: str


# Learner-facing citation: no score, no IDs of internal rows, truncated snippet
class MessageSource(BaseModel):
    document_title: str
    chunk_index: int
    snippet: str = Field(max_length=300)
