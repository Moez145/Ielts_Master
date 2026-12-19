import uuid
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

NotificationType = Literal["system", "practice", "evaluation", "subscription", "reminder"]


class NotificationBase(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    message: str = Field(min_length=1)
    notification_type: NotificationType

    model_config = ConfigDict(from_attributes=True)


# Internal only: created by services (evaluation finished, reminder due, etc.)
class NotificationCreate(NotificationBase):
    user_id: uuid.UUID


class NotificationResponse(NotificationBase):
    id: uuid.UUID
    is_read: bool
    read_at: datetime | None = None
    created_at: datetime


# Client-facing: bulk mark as read
class NotificationMarkRead(BaseModel):
    notification_ids: list[uuid.UUID] = Field(min_length=1, max_length=100)


class UnreadCountResponse(BaseModel):
    unread_count: int = Field(ge=0)
