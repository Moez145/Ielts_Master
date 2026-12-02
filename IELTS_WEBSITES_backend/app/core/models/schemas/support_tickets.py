import uuid
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

TicketStatus = Literal["open", "in_progress", "resolved", "closed"]
TicketPriority = Literal["low", "medium", "high", "urgent"]
UserTicketPriority = Literal["low", "medium", "high"]  # "urgent" is staff-only


class SupportTicketBase(BaseModel):
    subject: str = Field(min_length=3, max_length=255)
    description: str = Field(min_length=10, max_length=10000)

    model_config = ConfigDict(from_attributes=True)

    @field_validator("subject", "description")
    @classmethod
    def strip_text(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("cannot be blank")
        return v


# Client-facing: user_id comes from the token, status starts "open"
class SupportTicketCreate(SupportTicketBase):
    priority: UserTicketPriority = "medium"


# Client-facing: the only change a learner can make is closing their own ticket
class SupportTicketUserUpdate(BaseModel):
    status: Literal["closed"]


# Staff only
class SupportTicketStaffUpdate(BaseModel):
    status: TicketStatus | None = None
    priority: TicketPriority | None = None


# Learner-facing list view: no description
class SupportTicketListItem(BaseModel):
    id: uuid.UUID
    subject: str
    status: TicketStatus
    priority: TicketPriority
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class SupportTicketResponse(SupportTicketBase):
    id: uuid.UUID
    status: TicketStatus
    priority: TicketPriority
    created_at: datetime
    updated_at: datetime


# Staff view: adds the requester
class SupportTicketStaffResponse(SupportTicketResponse):
    user_id: uuid.UUID