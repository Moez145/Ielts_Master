import json
import re
import uuid
from datetime import date
from typing import Any

from pydantic import (
    AwareDatetime,
    AliasChoices,
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
)

ACTIVITY_TYPE_PATTERN = re.compile(
    r"^[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)*$"
)

MAX_METADATA_BYTES = 4096


class UserActivityBase(BaseModel):
    activity_type: str = Field(min_length=1, max_length=100)
    entity_id: uuid.UUID | None = None

    # Database column: metadata
    # ORM attribute: activity_metadata
    activity_metadata: dict[str, Any] | None = Field(
        default=None,
        validation_alias=AliasChoices(
            "activity_metadata",
            "metadata",
        ),
        serialization_alias="metadata",
    )

    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True,
    )

    @field_validator("activity_type")
    @classmethod
    def check_activity_type(cls, v: str) -> str:
        v = v.strip()

        if not ACTIVITY_TYPE_PATTERN.fullmatch(v):
            raise ValueError(
                "activity_type must be dotted snake_case, "
                "e.g. 'lesson.completed'"
            )

        return v

    @field_validator("activity_metadata")
    @classmethod
    def limit_metadata_size(
        cls,
        v: dict[str, Any] | None,
    ) -> dict[str, Any] | None:

        if v is not None:
            try:
                serialized = json.dumps(
                    v,
                    ensure_ascii=False,
                    separators=(",", ":"),
                    allow_nan=False,
                ).encode("utf-8")
            except (TypeError, ValueError):
                raise ValueError(
                    "metadata must contain JSON-serializable values"
                )

            if len(serialized) > MAX_METADATA_BYTES:
                raise ValueError("metadata exceeds the 4096-byte limit")

        return v


# Internal only
class UserActivityCreate(UserActivityBase):
    user_id: uuid.UUID


# Client-facing activity feed
class UserActivityResponse(UserActivityBase):
    id: uuid.UUID
    created_at: AwareDatetime


# Admin view
class UserActivityAdminResponse(UserActivityResponse):
    user_id: uuid.UUID


# Dashboard/streak summary
class ActivityDaySummary(BaseModel):
    day: date
    events: int = Field(ge=0)
