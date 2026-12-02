import uuid
from datetime import datetime
from typing import Any

from pydantic import AliasChoices, BaseModel, ConfigDict, Field, IPvAnyAddress


class AuditLogBase(BaseModel):
    action: str = Field(min_length=1, max_length=100)
    entity_type: str | None = Field(default=None, max_length=100)
    entity_id: uuid.UUID | None = None
    ip_address: IPvAnyAddress | None = None
    user_agent: str | None = Field(default=None, max_length=255)

    # DB column is "metadata", the ORM attribute is "metadata_"
    metadata: dict[str, Any] | None = Field(
        default=None,
        validation_alias=AliasChoices("metadata_", "metadata"),
        serialization_alias="metadata",
    )

    model_config = ConfigDict(from_attributes=True, populate_by_name=True)


class AuditLogCreate(AuditLogBase):
    # Optional because failed logins and system jobs have no user
    user_id: uuid.UUID | None = None


class AuditLogResponse(AuditLogBase):
    id: uuid.UUID
    user_id: uuid.UUID | None
    created_at: datetime