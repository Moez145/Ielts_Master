
import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ChatSessionBase(BaseModel):
    skill: str | None = Field(default=None, max_length=255)

    model_config = ConfigDict(from_attributes=True)


class ChatSessionCreate(ChatSessionBase):
    pass


class ChatSessionResponse(ChatSessionBase):
    id: uuid.UUID
    user_id: uuid.UUID
    created_at: datetime
    updated_at: datetime
