import uuid
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

ChatRole = Literal["user", "assistant", "system"]


class ChatMessageBase(BaseModel):
    role: ChatRole
    content: str = Field(min_length=1, description="The content of the chat message")

    model_config = ConfigDict(from_attributes=True)


class ChatMessageCreate(BaseModel):
    """What a client may send. Role is forced to 'user'; session comes from the URL."""
    content: str = Field(min_length=1, description="The content of the chat message")


class ChatMessageResponse(ChatMessageBase):
    id: uuid.UUID
    session_id: uuid.UUID
    token_count: int = Field(ge=0, description="The number of tokens in the chat message")
    created_at: datetime
