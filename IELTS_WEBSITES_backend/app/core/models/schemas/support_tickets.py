import uuid
from typing import Literal, Self

from pydantic import (
    AwareDatetime,
    BaseModel,
    ConfigDict,
    Field,
    model_validator,
)

TicketStatus = Literal[
    "open",
    "in_progress",
    "resolved",
    "closed",
]

TicketPriority = Literal[
    "low",
    "medium",
    "high",
    "urgent",
]

UserTicketPriority = Literal["low", "medium", "high"]


class SupportTicketBase(BaseModel):
    subject: str = Field(min_length=3, max_length=255)
    description: str = Field(min_length=10, max_length=10000)

    model_config = ConfigDict(from_attributes=True, str_strip_whitespace=True)


# Client-facing: user_id comes from the authenticated user
class SupportTicketCreate(SupportTicketBase):
    priority: UserTicketPriority = "medium"


# Client-facing: learners can only close their own tickets
class SupportTicketUserUpdate(BaseModel):
    status: Literal["closed"]


# Staff-only PATCH
class SupportTicketStaffUpdate(BaseModel):
    status: TicketStatus | None = None
    priority: TicketPriority | None = None

    @model_validator(mode="after")
    def validate_update(self) -> Self:
        if not self.model_fields_set:
            raise ValueError("At least one field must be provided")

        return self


# Learner-facing list view
class SupportTicketListItem(BaseModel):
    id: uuid.UUID
    subject: str
    status: TicketStatus
    priority: TicketPriority
    created_at: AwareDatetime
    updated_at: AwareDatetime

    model_config = ConfigDict(from_attributes=True)


# Standard response
class SupportTicketResponse(SupportTicketBase):
    id: uuid.UUID
    status: TicketStatus
    priority: TicketPriority
    created_at: AwareDatetime
    updated_at: AwareDatetime


# Staff-only response
class SupportTicketStaffResponse(SupportTicketResponse):
    user_id: uuid.UUID
