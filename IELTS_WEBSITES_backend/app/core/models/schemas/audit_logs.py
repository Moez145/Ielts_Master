import uuid
from datetime import datetime
from typing import Any

from pydantic import (
    AliasChoices,
    BaseModel,
    ConfigDict,
    Field,
)


class AuditLogBase(BaseModel):
    action: str | None = Field(default=None, max_length=100)
    entity_type: str | None = Field(default=None, max_length=100)
    entity_id: uuid.UUID | None = None
    ip_address: str | None = Field(default=None, max_length=100)
    user_agent: str | None = Field(default=None, max_length=255)

    metadata: dict[str, Any] | None = Field(
        default=None,
        validation_alias=AliasChoices("metadata_audit", "metadata"),
        serialization_alias="metadata",
    )

    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True,
    )


class AuditLogCreate(AuditLogBase):
    user_id: uuid.UUID


class AuditLogResponse(AuditLogBase):
    id: uuid.UUID
    user_id: uuid.UUID
    created_at: datetime
