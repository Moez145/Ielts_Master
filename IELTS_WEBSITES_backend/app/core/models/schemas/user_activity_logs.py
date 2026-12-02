import re
import uuid
from datetime import datetime
from typing import Any

from pydantic import (
    AliasChoices,
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
)

ACTIVITY_TYPE_PATTERN = re.compile(r"^[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)*$")
MAX_METADATA_BYTES = 4096


class UserActivityBase(BaseModel):
    activity_type: str = Field(min_length=1, max_length=100)
    entity_id: uuid.UUID | None = None

    # DB column is "metadata", the ORM attribute is "activity_metadata"
    activity_metadata: dict[str, Any] | None = Field(
        default=None,
        validation_alias=AliasChoices("activity_metadata", "metadata"),
        serialization_alias="metadata",
    )

    model_config = ConfigDict(from_attributes=True, populate_by_name=True)

    @field_validator("activity_type")
    @classmethod
    def check_activity_type(cls, v: str) -> str:
        if not ACTIVITY_TYPE_PATTERN.match(v):
            raise ValueError("activity_type must be dotted snake_case, e.g. 'lesson.completed'")
        return v

    @field_validator("activity_metadata")
    @classmethod
    def limit_metadata_size(cls, v: dict[str, Any] | None) -> dict[str, Any] | None:
        if v is not None and len(str(v).encode()) > MAX_METADATA_BYTES:
            raise ValueError("metadata is too large")
        return v


# Internal only: written by services as things happen
class UserActivityCreate(UserActivityBase):
    user_id: uuid.UUID


# Client-facing: the user's own activity feed
class UserActivityResponse(UserActivityBase):
    id: uuid.UUID
    created_at: datetime


# Admin view: adds the user
class UserActivityAdminResponse(UserActivityResponse):
    user_id: uuid.UUID


# Aggregates for a dashboard or streak widget
class ActivityDaySummary(BaseModel):
    day: datetime
    events: int = Field(ge=0)